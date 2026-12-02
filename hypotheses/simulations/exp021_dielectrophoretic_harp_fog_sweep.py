#!/usr/bin/env python3
"""
AI Edison In Silico Simulation Sweep: EXP-20261202-021
Sub-Corona Dielectrophoretic Harp Fog & Mist Harvester (Vector 98)

Coupled Aerodynamic-Stokes & Capacitive-DEP Trajectory Solver:
1. Models a staggered array of N_rows PTFE-insulated vertical micro-wires
   (core radius r_core, PTFE jacket thickness t_ptfe, outer radius r_w,
   lateral pitch Lambda, alternating +/- V0) in a fog/mist airstream at U_air.
2. Enforces strict sub-corona air surface field E_surf <= 1.80 MV/m (including
   a 1.6x safety margin below 3.0 MV/m air breakdown to prevent micro-corona
   on shed droplets) and PTFE dielectric stress <= 20 MV/m.
3. Integrates radial DEP velocity v_DEP(r) + Stokes aerodynamic impaction
   for neutral water droplets (d_drop = 6 to 24 um, eps_r = 80) across
   N_rows staggered stages, plus aerodynamic pressure drop Delta_P.

Pure Python standard library (zero external dependencies).
"""

import math
import random
import time
from typing import Any, Dict, List


def evaluate_dep_harp_trial(
    r_core_um: float,
    t_ptfe_um: float,
    lambda_mm: float,
    v0_volts: float,
    n_rows: int,
    u_air_ms: float,
    d_drop_um: float,
) -> Dict[str, Any]:
    """Evaluate a single parameter set for sub-corona DEP fog harvesting."""
    eps0 = 8.854187817e-12
    eps_w = 80.0
    eps_ptfe = 2.1
    rho_w = 998.0
    rho_air = 1.204
    mu_air = 1.81e-5
    k_cm = (eps_w - 1.0) / (eps_w + 2.0)  # +0.9634

    r_core = r_core_um * 1e-6
    t_ptfe = t_ptfe_um * 1e-6
    r_w = r_core + t_ptfe
    lam = lambda_mm * 1e-3
    r_drop = 0.5 * d_drop_um * 1e-6

    if lam <= 4.0 * r_w:
        return {"status": "FAIL_GEOMETRY_OVERLAP"}

    # 1. Capacitive voltage division across PTFE jacket + air gap
    # Capacitance per unit length of twin-wire: C_air ~ pi*eps0 / ln(lam / r_w)
    # PTFE coaxial capacitance per wire: C_ptfe = 2*pi*eps0*eps_ptfe / ln(r_w / r_core)
    ln_air = math.log(lam / r_w)
    ln_ptfe = math.log(r_w / r_core)
    # Series combination for two wires (2 * 1/C_ptfe + 1/C_air)
    inv_c_air = ln_air / (math.pi * eps0)
    inv_c_ptfe_pair = ln_ptfe / (math.pi * eps0 * eps_ptfe)
    f_air = inv_c_air / (inv_c_air + inv_c_ptfe_pair)

    delta_v_air = (2.0 * v0_volts) * f_air
    delta_v_ptfe = (2.0 * v0_volts) * (1.0 - f_air)

    # Peak electric field in air at PTFE outer surface r = r_w
    e_surf_air = delta_v_air / (2.0 * r_w * ln_air)
    # Peak electric field inside PTFE at core surface r = r_core
    e_core_ptfe = (0.5 * delta_v_ptfe) / (r_core * ln_ptfe)

    # Hard sub-corona lock: <= 1.80 MV/m (1.67x margin below 3.0 MV/m for wet droplets)
    if e_surf_air > 1.80e6:
        return {"status": "FAIL_CORONA_RISK"}

    # PTFE breakdown safety lock: <= 20.0 MV/m (3x below 60 MV/m)
    if e_core_ptfe > 20.0e6:
        return {"status": "FAIL_PTFE_BREAKDOWN"}

    # 2. Aerodynamic pressure drop across N_rows staggered wire harp
    re_w = (rho_air * u_air_ms * (2.0 * r_w)) / mu_air
    if re_w < 1.0:
        c_d = 10.0
    elif re_w < 1000.0:
        c_d = 1.0 + 10.0 * (re_w ** -0.67)
    else:
        c_d = 1.1
    blockage = (2.0 * r_w) / lam
    delta_p = n_rows * 0.5 * rho_air * (u_air_ms ** 2) * c_d * blockage
    if delta_p > 25.0:
        return {"status": "FAIL_HIGH_PRESSURE_DROP"}

    # 3. Capture efficiency per row: inertial Stokes impaction + DEP capture radius
    stokes = (rho_w * ((2.0 * r_drop) ** 2) * u_air_ms) / (18.0 * mu_air * (2.0 * r_w))
    # Langmuir-Blodgett inertial impaction efficiency (zero for St <= 0.125 critical Stokes)
    if stokes <= 0.125:
        eta_stokes = 0.0
    else:
        eta_stokes = ((stokes - 0.125) / (stokes + 0.65)) ** 2

    # Passive geometric interception + inertial impaction per row
    eta_passive_row = min(((2.0 * r_w) / lam) * max(eta_stokes, 0.15), 0.95)
    eta_passive = 1.0 - ((1.0 - eta_passive_row) ** n_rows)

    # DEP capture: integrate dr/dt = -v_DEP(r) over effective wire interaction time
    # v_DEP(r) = (eps0 * r_drop^2 * k_cm / (3 * mu_air)) * |grad E^2(r)|
    # With E(r) ~ E_surf * (r_w / r), |grad E^2(r)| = 2 * E_surf^2 * r_w^2 / r^3
    k_dep = (2.0 * eps0 * (r_drop ** 2) * k_cm * (e_surf_air ** 2) * (r_w ** 2)) / (
        3.0 * mu_air
    )
    t_row = lam / max(u_air_ms, 0.1)
    r_cap = (r_w ** 4 + 4.0 * k_dep * t_row) ** 0.25
    r_eff = min(r_cap, 0.5 * lam)
    eta_dep_row = min((2.0 * r_eff) / lam, 0.95)

    # Combined single-row capture probability
    eta_row = max(eta_passive_row, eta_dep_row)
    eta_total = 1.0 - ((1.0 - eta_row) ** n_rows)

    if eta_total < 0.70:
        return {"status": "FAIL_LOW_CAPTURE"}

    gain_ratio = eta_total / max(eta_passive, 1e-4)
    if gain_ratio < 1.50:
        return {"status": "FAIL_INSUFFICIENT_DEP_GAIN"}

    return {
        "status": "PASS",
        "r_core_um": r_core_um,
        "t_ptfe_um": t_ptfe_um,
        "r_w_um": r_w * 1e6,
        "lambda_mm": lambda_mm,
        "v0_volts": v0_volts,
        "n_rows": n_rows,
        "u_air_ms": u_air_ms,
        "d_drop_um": d_drop_um,
        "e_surf_mv_m": e_surf_air / 1e6,
        "e_ptfe_mv_m": e_core_ptfe / 1e6,
        "delta_p_pa": delta_p,
        "stokes": stokes,
        "eta_passive": eta_passive,
        "eta_total": eta_total,
        "gain_ratio": gain_ratio,
    }


def run_sweep(n_trials: int = 10000, seed: int = 20261202) -> None:
    rng = random.Random(seed)
    t0 = time.time()

    counts: Dict[str, int] = {}
    passed: List[Dict[str, Any]] = []

    for _ in range(n_trials):
        r_core_um = rng.uniform(35.0, 100.0)
        t_ptfe_um = rng.uniform(15.0, 60.0)
        lambda_mm = rng.uniform(0.6, 2.2)
        v0_volts = rng.uniform(300.0, 1500.0)
        n_rows = rng.randint(4, 14)
        u_air_ms = rng.uniform(0.4, 2.5)
        d_drop_um = rng.uniform(6.0, 24.0)

        res = evaluate_dep_harp_trial(
            r_core_um, t_ptfe_um, lambda_mm, v0_volts, n_rows, u_air_ms, d_drop_um
        )
        st = res["status"]
        counts[st] = counts.get(st, 0) + 1
        if st == "PASS":
            passed.append(res)

    dt = time.time() - t0
    print(f"EXP-20261202-021 Sweep: {n_trials} trials in {dt:.3f} s")
    for k in sorted(counts.keys()):
        print(f"  {k}: {counts[k]} ({100.0 * counts[k] / n_trials:.2f}%)")

    if passed:
        # Champion: highest capture efficiency on fine droplets (d_drop <= 12 um) with delta_p <= 12 Pa
        fine = [p for p in passed if p["d_drop_um"] <= 12.0 and p["delta_p_pa"] <= 12.0]
        pool = fine if fine else passed
        champ = max(pool, key=lambda x: x["gain_ratio"] * x["eta_total"])
        print("\nChampion Configuration (sub-corona fine-fog capture):")
        for k, v in champ.items():
            if k != "status":
                print(f"  {k}: {v:.4f}" if isinstance(v, float) else f"  {k}: {v}")
    else:
        print("\nNO PASSING CONFIGURATIONS FOUND.")
        raise SystemExit(1)


if __name__ == "__main__":
    run_sweep()
