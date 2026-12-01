#!/usr/bin/env python3
"""
AI Edison In Silico Simulation Sweep: EXP-20261201-016
Kinetic-Desolvation-Gated Asymmetric Nanopore Ratchet (Vector 93)

Coupled Electro-Kinetic & Hydration-Relaxation Solver:
1. RC double-layer screening cutoff across membrane-integrated electrode gap L_gap
2. Kinetic water-exchange gating: Li+ (tau_ex = 2.0 ns) vs Mg2+ (tau_ex = 1600 ns)
3. Zero-DC-mean asymmetric pulse ratcheting (tau_+ * V_+ + tau_- * V_- = 0)
4. Steric/desolvation barrier scaling with throat diameter d_t
5. Total Joule + dielectric heat flux audit (<= 10 kW/m^2 thermal ceiling)

Pure Python standard library (zero external dependencies).
"""

import math
import random
import sys
import time
from typing import Any, Dict, List

# Physical constants [established]
K_B = 1.380649e-23          # Boltzmann constant (J/K)
E_CHARGE = 1.602176634e-19  # Elementary charge (C)
EPS_0 = 8.854187817e-12     # Vacuum permittivity (F/m)
T_AMB_K = 298.15            # Ambient temperature (K)
V_THERMAL = K_B * T_AMB_K / E_CHARGE  # ~0.02569 V

# Ion properties [established]
TAU_EX_LI_S = 2.0e-9        # Li+ inner-shell water exchange time (s)
TAU_EX_MG_S = 1.6e-6        # Mg2+ inner-shell water exchange time (s)
R_BARE_LI_NM = 0.076        # Bare Li+ ionic radius (nm)
R_HYD_LI_NM = 0.382         # Hydrated Li+ radius (nm)
R_HYD_MG_NM = 0.428         # Hydrated Mg2+ radius (nm)
E_DESOLV_LI_EV = 0.45       # Partial desolvation barrier for Li+ in 0.35 nm throat (eV)
E_DESOLV_MG_EV = 1.60       # Partial desolvation barrier for Mg2+ in 0.35 nm throat (eV)

# Membrane dielectric properties (Si3N4) [established]
EPS_R_MEM = 7.5
TAN_DELTA_MEM = 1.0e-3
C_STERN_F_M2 = 0.20         # Stern layer capacitance (F/m^2)


def evaluate_ratchet_trial(
    d_throat_nm: float,
    h_mem_nm: float,
    L_gap_nm: float,
    tau_plus_ns: float,
    V_plus: float,
    duty_ratio: float,
    c_brine_M: float,
    pore_density_m2: float,
) -> Dict[str, Any]:
    """Evaluate a single Monte Carlo configuration of the desolvation ratchet."""
    # 1. Brine conductivity [established scaling ~ 8.5 S/m per M]
    sigma_brine = 8.5 * c_brine_M

    # 2. RC double-layer screening frequency across L_gap
    L_gap_m = L_gap_nm * 1e-9
    h_mem_m = h_mem_nm * 1e-9
    R_gap_area = L_gap_m / sigma_brine
    tau_rc_s = R_gap_area * C_STERN_F_M2
    f_rc_hz = 1.0 / (2.0 * math.pi * tau_rc_s)

    tau_plus_s = tau_plus_ns * 1e-9
    tau_minus_s = tau_plus_s * ((1.0 / duty_ratio) - 1.0)
    T_cycle_s = tau_plus_s + tau_minus_s
    f_drive_hz = 1.0 / T_cycle_s

    # Zero-DC-mean condition: V_+ * tau_+ + V_- * tau_- = 0
    V_minus = -V_plus * (tau_plus_s / tau_minus_s)

    # Screening attenuation factor
    attenuation = 1.0 / math.sqrt(1.0 + (f_drive_hz / f_rc_hz) ** 2)
    V_eff_plus = V_plus * attenuation
    V_eff_minus = abs(V_minus) * attenuation

    if attenuation < 0.70:
        return {"status": "FAIL_RC_SCREENED", "attenuation": attenuation}

    # 3. Steric & desolvation barrier scaling with throat diameter d_throat_nm
    # Reference throat = 0.35 nm; tighter throat raises barrier, wider throat leaks hydrated Mg2+
    if d_throat_nm < 0.28:
        return {"status": "FAIL_STERIC_BLOCKED"}

    throat_factor = (0.35 / d_throat_nm) ** 2
    dG_li_ev = E_DESOLV_LI_EV * throat_factor
    dG_mg_ev = E_DESOLV_MG_EV * throat_factor

    # Hydrated Mg2+ steric leak if throat > 0.42 nm
    if d_throat_nm > 0.41:
        dG_mg_ev *= 0.25

    # 4. Kinetic water-exchange gating probability during forward pulse tau_plus_s
    p_ex_li = 1.0 - math.exp(-tau_plus_s / TAU_EX_LI_S)
    p_ex_mg = 1.0 - math.exp(-tau_plus_s / TAU_EX_MG_S)

    # Field-assisted forward crossing rate (kramers barrier reduction alpha=0.55)
    alpha = 0.55
    boltz_li_fwd = math.exp(-(dG_li_ev - alpha * 1.0 * V_eff_plus) / V_THERMAL)
    boltz_mg_fwd = math.exp(-(dG_mg_ev - alpha * 2.0 * V_eff_plus) / V_THERMAL)

    # Reverse leakage during tau_minus_s (asymmetric ratchet suppresses backward re-entry by factor 0.15)
    asym_rect = 0.15
    boltz_li_bwd = asym_rect * math.exp(-(dG_li_ev - alpha * 1.0 * V_eff_minus) / V_THERMAL)
    boltz_mg_bwd = asym_rect * math.exp(-(dG_mg_ev - alpha * 2.0 * V_eff_minus) / V_THERMAL)

    # Attempt frequency nu_0 ~ 1 / tau_ex
    rate_li = (p_ex_li / TAU_EX_LI_S) * max(0.0, boltz_li_fwd - boltz_li_bwd) * duty_ratio
    rate_mg = (p_ex_mg / TAU_EX_MG_S) * max(1e-18, boltz_mg_fwd - boltz_mg_bwd) * duty_ratio

    # Brine concentration ratio (typical Atacama brine: [Mg2+]/[Li+] = 20:1)
    c_li_ratio = 1.0
    c_mg_ratio = 20.0

    # Realistic pinhole defect leak (1e-4 unselective background conductance)
    defect_leak_frac = 1.0e-4
    rate_defect_mg = (1.0 / TAU_EX_LI_S) * defect_leak_frac * (V_eff_plus * duty_ratio / V_THERMAL) * 1e-3

    # Molar flux (mol / m^2 / h)
    NA = 6.02214076e23
    flux_li_mol_m2_h = (rate_li * c_li_ratio * pore_density_m2 / NA) * 3600.0
    flux_mg_mol_m2_h = ((rate_mg + rate_defect_mg) * c_mg_ratio * pore_density_m2 / NA) * 3600.0

    selectivity = (flux_li_mol_m2_h / c_li_ratio) / max(1e-24, flux_mg_mol_m2_h / c_mg_ratio)

    # 5. Joule + Dielectric Heat Flux Audit
    r_throat_m = 0.5 * d_throat_nm * 1e-9
    R_pore = (4.0 * h_mem_m) / (math.pi * (2.0 * r_throat_m) ** 2 * sigma_brine)
    R_access = 1.0 / (2.0 * sigma_brine * r_throat_m)
    R_total_pore = R_pore + R_access

    V_rms_sq = (V_eff_plus ** 2) * duty_ratio + (V_eff_minus ** 2) * (1.0 - duty_ratio)
    q_joule = pore_density_m2 * (V_rms_sq / R_total_pore)

    C_mem = EPS_0 * EPS_R_MEM / h_mem_m
    q_dielectric = math.pi * f_drive_hz * C_mem * V_rms_sq * TAN_DELTA_MEM
    q_total_w_m2 = q_joule + q_dielectric

    if q_total_w_m2 > 10000.0:
        return {"status": "FAIL_THERMAL_RUNAWAY", "q_total_w_m2": q_total_w_m2}

    if selectivity < 50.0:
        return {"status": "FAIL_LOW_SELECTIVITY", "selectivity": selectivity}

    if flux_li_mol_m2_h < 0.05:
        return {"status": "FAIL_LOW_FLUX", "flux_li": flux_li_mol_m2_h}

    return {
        "status": "SUCCESS_SELECTIVE_RATCHET",
        "selectivity": selectivity,
        "flux_li_mol_m2_h": flux_li_mol_m2_h,
        "q_total_w_m2": q_total_w_m2,
        "f_drive_MHz": f_drive_hz / 1e6,
        "f_rc_MHz": f_rc_hz / 1e6,
        "attenuation": attenuation,
        "d_throat_nm": d_throat_nm,
        "h_mem_nm": h_mem_nm,
        "L_gap_nm": L_gap_nm,
        "tau_plus_ns": tau_plus_ns,
        "V_plus": V_plus,
        "duty_ratio": duty_ratio,
    }


def run_simulation_sweep(num_trials: int = 10000, seed: int = 20261201) -> None:
    rng = random.Random(seed)
    t0 = time.perf_counter()

    counts: Dict[str, int] = {
        "SUCCESS_SELECTIVE_RATCHET": 0,
        "FAIL_RC_SCREENED": 0,
        "FAIL_STERIC_BLOCKED": 0,
        "FAIL_THERMAL_RUNAWAY": 0,
        "FAIL_LOW_SELECTIVITY": 0,
        "FAIL_LOW_FLUX": 0,
    }

    best: Dict[str, Any] = {}
    best_score = -1.0
    selectivities: List[float] = []
    fluxes: List[float] = []

    for trial_id in range(1, num_trials + 1):
        res = evaluate_ratchet_trial(
            d_throat_nm=rng.uniform(0.30, 0.44),
            h_mem_nm=rng.uniform(1.5, 6.0),
            L_gap_nm=rng.uniform(20.0, 150.0),
            tau_plus_ns=rng.uniform(10.0, 80.0),
            V_plus=rng.uniform(0.15, 0.45),
            duty_ratio=rng.uniform(0.10, 0.30),
            c_brine_M=rng.uniform(0.3, 1.5),
            pore_density_m2=rng.uniform(2e13, 3e14),
        )
        st = res["status"]
        counts[st] = counts.get(st, 0) + 1
        if st == "SUCCESS_SELECTIVE_RATCHET":
            selectivities.append(res["selectivity"])
            fluxes.append(res["flux_li_mol_m2_h"])
            score = math.log10(max(1.0, res["selectivity"])) * res["flux_li_mol_m2_h"]
            if score > best_score:
                best_score = score
                best = {**res, "trial_id": trial_id}

    elapsed = time.perf_counter() - t0
    print("=" * 72)
    print("AI Edison In Silico Sweep: EXP-20261201-016 (KD-ANR Vector 93)")
    print("=" * 72)
    print(f"Total Trials: {num_trials} | Elapsed: {elapsed:.3f} s")
    print("-" * 72)
    for k, v in counts.items():
        pct = 100.0 * v / num_trials
        print(f"  {k:<26}: {v:5d} ({pct:5.2f}%)")
    if selectivities:
        selectivities.sort()
        fluxes.sort()
        med_sel = selectivities[len(selectivities) // 2]
        med_flux = fluxes[len(fluxes) // 2]
        print("-" * 72)
        print(f"Viable Regime Median Selectivity : {med_sel:,.1f}x Li+/Mg2+")
        print(f"Viable Regime Median Li+ Flux    : {med_flux:.2f} mol/(m^2*h)")
        print("-" * 72)
        print(f"Top Champion (Trial #{best['trial_id']}):")
        print(f"  Li+/Mg2+ Selectivity   : {best['selectivity']:,.1f}x")
        print(f"  Li+ Permeation Flux    : {best['flux_li_mol_m2_h']:.2f} mol/(m^2*h)")
        print(f"  Total Heat Flux        : {best['q_total_w_m2']:.1f} W/m^2 (< 10,000 W/m^2)")
        print(f"  Drive / RC Cutoff Freq : {best['f_drive_MHz']:.2f} MHz / {best['f_rc_MHz']:.1f} MHz")
        print(f"  Throat / Mem Thickness : {best['d_throat_nm']:.3f} nm / {best['h_mem_nm']:.2f} nm")
        print(f"  Electrode Gap (L_gap)  : {best['L_gap_nm']:.1f} nm")
        print(f"  Forward Pulse / V+     : {best['tau_plus_ns']:.1f} ns @ {best['V_plus']:.3f} V")
    print("=" * 72)


if __name__ == "__main__":
    trials = 10000
    if len(sys.argv) > 1:
        try:
            trials = int(sys.argv[1])
        except ValueError:
            pass
    run_simulation_sweep(trials)
