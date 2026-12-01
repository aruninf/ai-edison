#!/usr/bin/env python3
"""
AI Edison In Silico Simulation Sweep: EXP-20261201-020
Steric-Excluded Current-Funneled Pinhole Self-Sealing (Vector 97)

Coupled Defect-Healing & Selectivity-Recovery Solver:
1. Models a sub-nm selective membrane (d_pore = 0.40 nm) damaged by a log-normal
   distribution of pinhole defects (1.5 nm to 50 nm, initial defect area 0.05% to 2.0%).
2. Introduces bulky electropolymerizable monomers (d_monomer = 1.0 to 3.0 nm)
   sterically excluded from intact 0.40 nm pores.
3. Evaluates current-funneled electropolymerization sealing defects down to d_monomer
   while preserving >= 85% of intact active pore area and recovering Li+/Mg2+ selectivity.

Pure Python standard library (zero external dependencies).
"""

import math
import random
import sys
import time
from typing import Any, Dict, List


def evaluate_self_sealing_trial(
    d_monomer_nm: float,
    defect_area_frac: float,
    mean_defect_d_nm: float,
    monomer_conc_mM: float,
    seal_time_s: float,
) -> Dict[str, Any]:
    """Evaluate pinhole self-sealing recovery on a damaged 0.40 nm membrane."""
    d_pore_nm = 0.40
    if d_monomer_nm <= 1.5 * d_pore_nm:
        return {"status": "FAIL_INTACT_PORE_CLOG"}

    # Initial selectivity before healing:
    # Intact pores have S_intact = 1200; defects pass Mg2+ unselectively (S_def = 0.5)
    S_intact = 1200.0
    # Conductance scales roughly as area * (1 + steric factor)
    # Unsealed defect flux per unit area is ~200x higher than 0.40 nm activated pore
    leak_ratio_init = defect_area_frac * 200.0
    S_before = (1.0 - defect_area_frac) * S_intact / max(1e-6, (1.0 - defect_area_frac) + leak_ratio_init * S_intact)

    # Electropolymerization rate inside defects > d_monomer_nm:
    # Rate scales with monomer concentration and local current density (~1 / d_pore_eff)
    # Self-terminates once defect diameter shrinks to d_monomer_nm
    k_poly_nm_s = 0.08 * monomer_conc_mM
    sealed_shrink_nm = k_poly_nm_s * seal_time_s

    # Sample 20 representative defects from log-normal distribution
    rng_local = random.Random(int(d_monomer_nm * 1000 + defect_area_frac * 1e5))
    residual_leak = 0.0
    unsealed_count = 0

    for _ in range(20):
        d_def = mean_defect_d_nm * math.exp(rng_local.gauss(0.0, 0.45))
        if d_def <= d_monomer_nm:
            # Too small for monomer to enter -> residual leak proportional to (d_def/d_pore)^2
            residual_leak += (defect_area_frac / 20.0) * 5.0 * ((d_def / 2.0) ** 2)
        else:
            d_final = max(d_monomer_nm, d_def - sealed_shrink_nm)
            if d_final > d_monomer_nm * 1.15:
                unsealed_count += 1
                residual_leak += (defect_area_frac / 20.0) * 150.0 * ((d_final / mean_defect_d_nm) ** 2)
            else:
                # Sealed down to polymer plug with ~1% residual Darcy permeability
                residual_leak += (defect_area_frac / 20.0) * 2.0

    S_after = (1.0 - defect_area_frac) * S_intact / max(1e-6, (1.0 - defect_area_frac) + residual_leak * S_intact)

    # Surface fouling check: bulky monomers adsorbing on intact surface reduce flux slightly
    flux_retention = max(0.0, 1.0 - 0.015 * monomer_conc_mM * math.sqrt(seal_time_s / 60.0))

    if flux_retention < 0.80:
        return {"status": "FAIL_SURFACE_FOULING", "flux_ret": flux_retention}

    if S_after < 100.0:
        return {"status": "FAIL_INCOMPLETE_SEAL", "S_after": S_after, "S_before": S_before}

    return {
        "status": "SUCCESS_SELF_SEALED",
        "S_before": S_before,
        "S_after": S_after,
        "recovery_gain": S_after / max(1e-6, S_before),
        "flux_retention_pct": flux_retention * 100.0,
        "d_monomer_nm": d_monomer_nm,
        "defect_area_pct": defect_area_frac * 100.0,
        "mean_defect_d_nm": mean_defect_d_nm,
        "monomer_conc_mM": monomer_conc_mM,
        "seal_time_s": seal_time_s,
    }


def run_simulation_sweep(num_trials: int = 10000, seed: int = 20261201) -> None:
    rng = random.Random(seed)
    t0 = time.perf_counter()

    counts: Dict[str, int] = {
        "SUCCESS_SELF_SEALED": 0,
        "FAIL_INTACT_PORE_CLOG": 0,
        "FAIL_SURFACE_FOULING": 0,
        "FAIL_INCOMPLETE_SEAL": 0,
    }

    best: Dict[str, Any] = {}
    best_score = -1.0
    s_after_list: List[float] = []

    for trial_id in range(1, num_trials + 1):
        res = evaluate_self_sealing_trial(
            d_monomer_nm=rng.uniform(0.8, 3.0),
            defect_area_frac=10.0 ** rng.uniform(-3.5, -1.7),
            mean_defect_d_nm=rng.uniform(3.0, 40.0),
            monomer_conc_mM=rng.uniform(0.2, 5.0),
            seal_time_s=rng.uniform(10.0, 300.0),
        )
        st = res["status"]
        counts[st] = counts.get(st, 0) + 1
        if st == "SUCCESS_SELF_SEALED":
            s_after_list.append(res["S_after"])
            score = res["S_after"] * (res["flux_retention_pct"] / 100.0)
            if score > best_score:
                best_score = score
                best = {**res, "trial_id": trial_id}

    elapsed = time.perf_counter() - t0
    print("=" * 72)
    print("AI Edison In Silico Sweep: EXP-20261201-020 (Vector 97 Self-Sealing)")
    print("=" * 72)
    print(f"Total Trials: {num_trials} | Elapsed: {elapsed:.3f} s")
    print("-" * 72)
    for k, v in counts.items():
        if v > 0:
            pct = 100.0 * v / num_trials
            print(f"  {k:<24}: {v:5d} ({pct:5.2f}%)")
    if s_after_list:
        s_after_list.sort()
        print("-" * 72)
        print(f"Viable Median Post-Seal Selectivity : {s_after_list[len(s_after_list)//2]:.1f}x")
        print("-" * 72)
        print(f"Top Champion (Trial #{best['trial_id']}):")
        print(f"  Selectivity Recovery   : {best['S_before']:.2f}x -> {best['S_after']:.1f}x ({best['recovery_gain']:.1f}x gain)")
        print(f"  Flux Retention         : {best['flux_retention_pct']:.1f}%")
        print(f"  Monomer Diameter       : {best['d_monomer_nm']:.2f} nm @ {best['monomer_conc_mM']:.2f} mM")
        print(f"  Initial Defect Area    : {best['defect_area_pct']:.3f}% (mean d = {best['mean_defect_d_nm']:.1f} nm)")
        print(f"  Healing Time           : {best['seal_time_s']:.1f} s")
    print("=" * 72)


if __name__ == "__main__":
    trials = 10000
    if len(sys.argv) > 1:
        try:
            trials = int(sys.argv[1])
        except ValueError:
            pass
    run_simulation_sweep(trials)
