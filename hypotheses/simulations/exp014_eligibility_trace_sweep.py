#!/usr/bin/env python3
"""
10,000-Trial Monte Carlo Stress-Test for EXP-20261130-014:
Abiotic Physical Eligibility-Trace Selection (Vector 91),
including amorphous polymer barrier-height disorder (sigma_E).

Zero external dependencies (Python standard library only).
"""

import math
import random
import statistics
import time

NU_0 = 1.0e11  # Polymer matrix attempt frequency [s^-1] [established]


def integrate_3state(
    e_ab: float,
    e_star_a: float,
    e_star_b: float,
    de_global: float,
    dt_wait: float,
    t_broad: float,
    sigma_disorder: float,
    rng: random.Random,
    n_sub: int = 20,
) -> tuple[float, float]:
    """Return (P_B_tagged, P_B_bulk) averaged over n_sub disordered local sites."""
    p_b_tagged_sum = 0.0
    p_b_bulk_sum = 0.0

    for _ in range(n_sub):
        # Sample local free-volume barrier disorder in units of k_B*T
        d1 = rng.gauss(0.0, sigma_disorder)
        d2 = rng.gauss(0.0, sigma_disorder)
        d3 = rng.gauss(0.0, sigma_disorder)

        eb_ab = max(15.0, e_ab + d1)
        eb_sa = max(12.0, e_star_a + d2)
        eb_sb = max(15.0, e_star_b + d3)

        # Idle phase (0 -> dt_wait): tagged site starts in A*, untagged in A
        k_sa = NU_0 * math.exp(-eb_sa)
        k_sb_off = NU_0 * math.exp(-eb_sb)
        k_tot_off = k_sa + k_sb_off

        frac_leak_idle = (k_sb_off / k_tot_off) * (1.0 - math.exp(-k_tot_off * dt_wait))
        frac_star_rem = math.exp(-k_tot_off * dt_wait)

        # Broadcast phase (t_broad): global signal lowers A*->B by de_global, A->B by de_global
        k_sb_on = NU_0 * math.exp(-(eb_sb - de_global))
        k_ab_on = NU_0 * math.exp(-(eb_ab - de_global))
        k_tot_on = k_sa + k_sb_on

        frac_lock_on = frac_star_rem * (k_sb_on / k_tot_on) * (1.0 - math.exp(-k_tot_on * t_broad))
        p_b_tagged = min(1.0, frac_leak_idle + frac_lock_on)

        # Untagged bulk starts in A (also experiences idle + broadcast)
        k_ab_off = NU_0 * math.exp(-eb_ab)
        p_b_bulk = min(1.0, 1.0 - math.exp(-(k_ab_off * dt_wait + k_ab_on * t_broad)))

        p_b_tagged_sum += p_b_tagged
        p_b_bulk_sum += p_b_bulk

    return p_b_tagged_sum / n_sub, p_b_bulk_sum / n_sub


def main() -> None:
    t0 = time.perf_counter()
    rng = random.Random(20261130)
    n_trials = 10000

    viable = []
    disordered_surviving = 0

    for _ in range(n_trials):
        e_ab = rng.uniform(38.0, 44.0)
        e_sa = rng.uniform(23.0, 26.5)
        e_sb = rng.uniform(28.5, 33.0)
        de_global = rng.uniform(6.0, 10.5)
        dt_short = rng.uniform(1.0, 3.0)
        dt_long = 30.0
        t_broad = rng.uniform(0.5, 1.5)
        sigma_dis = rng.uniform(0.0, 3.0)

        p_short, p_bulk = integrate_3state(
            e_ab, e_sa, e_sb, de_global, dt_short, t_broad, sigma_dis, rng
        )
        p_long, _ = integrate_3state(
            e_ab, e_sa, e_sb, de_global, dt_long, t_broad, sigma_dis, rng
        )

        sel_bulk = p_short / max(p_bulk, 1e-12)
        sel_delay = p_short / max(p_long, 1e-12)

        is_viable = (
            p_short >= 0.50
            and p_bulk <= 0.05
            and sel_bulk >= 10.0
            and sel_delay >= 3.0
        )
        if is_viable:
            viable.append(
                {
                    "p_short": p_short,
                    "p_long": p_long,
                    "p_bulk": p_bulk,
                    "sel_bulk": sel_bulk,
                    "sel_delay": sel_delay,
                    "e_ab": e_ab,
                    "e_sa": e_sa,
                    "e_sb": e_sb,
                    "de_global": de_global,
                    "dt_short": dt_short,
                    "t_broad": t_broad,
                    "sigma_dis": sigma_dis,
                }
            )
            if sigma_dis >= 2.0:
                disordered_surviving += 1

    elapsed = time.perf_counter() - t0
    print(f"EXP-20261130-014 Simulation Sweep: {n_trials} trials in {elapsed:.3f} s")
    print(f"Viable regimes: {len(viable)} / {n_trials} ({100.0 * len(viable) / n_trials:.2f}%)")
    print(f"Surviving with high disorder (sigma >= 2.0 kBT): {disordered_surviving}")
    if viable:
        best = max(viable, key=lambda r: r["sel_bulk"])
        print(f"Median tagged conversion (dt_short): {statistics.median(r['p_short'] for r in viable)*100:.1f}%")
        print(f"Median bulk background (A->B): {statistics.median(r['p_bulk'] for r in viable)*100:.4f}%")
        print(f"Median spatial selectivity (tagged/bulk): {statistics.median(r['sel_bulk'] for r in viable):.1f}x")
        print(f"Median temporal selectivity (dt_short/30s): {statistics.median(r['sel_delay'] for r in viable):.1f}x")
        print("--- Top Discovered Champion ---")
        print(f"Spatial selectivity: {best['sel_bulk']:.1f}x | Temporal selectivity: {best['sel_delay']:.1f}x")
        print(f"P_short={best['p_short']*100:.1f}%, P_long={best['p_long']*100:.2f}%, P_bulk={best['p_bulk']*100:.6f}%")
        print(
            f"Barriers: dE_AB={best['e_ab']:.1f}, dE_A*A={best['e_sa']:.1f}, dE_A*B={best['e_sb']:.1f}, "
            f"dE_global={best['de_global']:.1f} kBT, sigma={best['sigma_dis']:.2f} kBT"
        )


if __name__ == "__main__":
    main()
