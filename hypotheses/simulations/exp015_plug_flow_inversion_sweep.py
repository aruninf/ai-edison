#!/usr/bin/env python3
"""
10,000-Trial Monte Carlo & Boundary-Value Sweep for EXP-20261130-015:
Wall-Localized Plug-Flow Inversion (Vector 90).

Zero external dependencies (Python standard library only).
"""

import math
import random
import statistics
import time

EPS_0 = 8.854187817e-12
K_B = 1.380649e-23


def main() -> None:
    t0 = time.perf_counter()
    rng = random.Random(20261130)
    n_trials = 10000
    viable = []

    for _ in range(n_trials):
        lambda_um = rng.uniform(20.0, 80.0)     # ITO pitch [um]
        h_half_um = rng.uniform(150.0, 400.0)   # Channel half-height [um]
        v_rms = rng.uniform(30.0, 100.0)        # Drive voltage [V]
        phi_vol = rng.uniform(0.005, 0.025)     # h-BN platelet vol fraction
        eta_core = rng.uniform(0.010, 0.025)    # Core viscosity [Pa*s]
        sigma_oil = rng.uniform(1e-10, 1e-8)    # Carrier conductivity [S/m]
        eps_r_oil = 2.2                         # PAO oil permittivity
        d_platelet = 200e-9                     # Platelet lateral size [m]

        delta_e_um = lambda_um / math.pi
        lam = delta_e_um / h_half_um
        e0 = v_rms / (lambda_um * 0.5e-6)  # Peak surface field [V/m]

        # Dielectrophoretic alignment energy vs kBT at 300 K
        # U_DEP ~ 0.5 * eps_0 * eps_r * V_p * E0^2
        vol_p = math.pi * ((d_platelet / 2.0) ** 2) * 10e-9
        u_dep = 0.5 * EPS_0 * eps_r_oil * vol_p * (e0 ** 2)
        align_ratio = u_dep / (K_B * 300.0)

        # Effective viscosity contrast beta (capped by crowding and chaining risk)
        # Chaining parameter: dipole-dipole coupling Lambda_chain = U_DEP * phi / kBT
        chain_param = align_ratio * phi_vol * 20.0
        beta = 1.0 + 3.5 * (1.0 - math.exp(-align_ratio / 2.0)) * (1.0 / (1.0 + 0.1 * chain_param))

        q_gain = ((1.0 - lam) ** 3) + beta * (1.0 - ((1.0 - lam) ** 3))
        dp_drop_pct = (1.0 - 1.0 / q_gain) * 100.0

        # Joule heating over 50 ms residence time in sheath
        q_joule = sigma_oil * (e0 ** 2)
        dT_joule = (q_joule * 0.050 * lam) / (850.0 * 2100.0)

        is_viable = (
            lam <= 0.12
            and align_ratio >= 2.0
            and chain_param <= 1.5
            and q_gain >= 1.25
            and dT_joule <= 0.05
        )
        if is_viable:
            viable.append(
                {
                    "lambda_um": lambda_um,
                    "h_half_um": h_half_um,
                    "v_rms": v_rms,
                    "phi_vol": phi_vol,
                    "delta_e_um": delta_e_um,
                    "lam": lam,
                    "align_ratio": align_ratio,
                    "chain_param": chain_param,
                    "beta": beta,
                    "q_gain": q_gain,
                    "dp_drop_pct": dp_drop_pct,
                    "dT_joule": dT_joule,
                }
            )

    elapsed = time.perf_counter() - t0
    print(f"EXP-20261130-015 Simulation Sweep: {n_trials} trials in {elapsed:.3f} s")
    print(f"Viable regimes: {len(viable)} / {n_trials} ({100.0 * len(viable) / n_trials:.2f}%)")
    if viable:
        best = max(viable, key=lambda r: r["q_gain"])
        print(f"Median flow gain (Q_on/Q_off): {statistics.median(r['q_gain'] for r in viable):.3f}x")
        print(f"Median pressure drop reduction: {statistics.median(r['dp_drop_pct'] for r in viable):.1f}%")
        print(f"Median sheath fraction (lambda): {statistics.median(r['lam'] for r in viable)*100:.2f}%")
        print(f"Median Joule heating: {statistics.median(r['dT_joule'] for r in viable):.5f} K")
        print("--- Top Discovered Champion ---")
        print(f"Flow gain: {best['q_gain']:.3f}x (-{best['dp_drop_pct']:.1f}% dP) | beta={best['beta']:.2f}")
        print(f"lambda_ITO={best['lambda_um']:.1f} um, h={best['h_half_um']:.1f} um, V={best['v_rms']:.1f} V, phi={best['phi_vol']*100:.2f}%")
        print(f"DEP/kBT={best['align_ratio']:.2f}, chain_param={best['chain_param']:.2f}, dT_Joule={best['dT_joule']:.5f} K")


if __name__ == "__main__":
    main()
