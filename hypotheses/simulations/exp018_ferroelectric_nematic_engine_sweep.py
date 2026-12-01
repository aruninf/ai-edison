#!/usr/bin/env python3
"""
AI Edison In Silico Simulation Sweep: EXP-20261201-018
Ferroelectric-Nematic Dielectric-Curie Kinetic Engine (Vector 95)

Coupled Electro-Hydro-Thermodynamic Solver:
1. Ferroelectric-nematic (N_F -> N) spontaneous polarization drop Delta_P_s across T_NF
2. Electrostatic Kelvin-polarization driving pressure Delta_P_drive = Delta_P_s * E
3. Poiseuille viscous drag audit for high-viscosity LC fluid (eta = 0.05-0.40 Pa*s)
4. Thermal regeneration Peclet/Fourier cooling audit (must cool < T_NF before re-entry)
5. Ionic Joule heating & dielectric breakdown audit (E <= 8 MV/m, sigma <= 1e-5 S/m)
6. Strict Second-Law Carnot bound (eta_mech < eta_Carnot)

Pure Python standard library (zero external dependencies).
"""

import math
import random
import sys
import time
from typing import Any, Dict, List

# Physical constants [established]
EPS_0 = 8.854187817e-12  # Vacuum permittivity (F/m)
T_NF_K = 350.0           # Transition temperature of blended N_F LC (K) [assumed blend]
RHO_LC = 1200.0          # Liquid crystal density (kg/m^3) [established order]
CP_LC = 1600.0           # Specific heat capacity (J/(kg*K)) [established order]
K_LC = 0.18              # Thermal conductivity of LC (W/(m*K)) [established order]
LATENT_NF_J_KG = 1500.0  # Weakly first-order N_F -> N transition enthalpy (J/kg) [assumed]
E_BD_MAX = 8.0e6         # Conservative dielectric breakdown limit (V/m)


def evaluate_nf_engine_trial(
    gap_h_um: float,
    loop_L_mm: float,
    E_field_MV_m: float,
    delta_T_K: float,
    P_s_C_m2: float,
    eta_Pa_s: float,
    sigma_S_m: float,
) -> Dict[str, Any]:
    """Evaluate a single Monte Carlo configuration of the N_F Dielectric-Curie Engine."""
    E_V_m = E_field_MV_m * 1e6
    if E_V_m > E_BD_MAX:
        return {"status": "FAIL_BREAKDOWN"}

    h_m = gap_h_um * 1e-6
    L_m = loop_L_mm * 1e-3
    w_m = 0.01  # 1 cm channel width

    # 0. Clausius-Clapeyron field-induced T_NF stabilization check:
    # dT_shift = (P_s * E) / (rho * dS_NF), where dS_NF = LATENT_NF_J_KG / T_NF_K
    dS_NF = LATENT_NF_J_KG / T_NF_K
    dT_shift_K = (P_s_C_m2 * E_V_m) / (RHO_LC * dS_NF)
    if delta_T_K <= 1.25 * dT_shift_K:
        return {"status": "FAIL_FIELD_LOCKED_NF", "dT_shift_K": dT_shift_K}

    # 1. Polarization-drop driving pressure (Pa)
    dP_drive_Pa = P_s_C_m2 * E_V_m

    # 2. Ionic screening check: fluid transit time tau_tr vs dielectric relaxation tau_e = eps / sigma
    # In N_F phase, effective eps_eff ~ P_s / (eps_0 * E) + 50
    eps_eff = (P_s_C_m2 / (EPS_0 * E_V_m)) + 50.0
    tau_relax_s = (EPS_0 * eps_eff) / max(1e-12, sigma_S_m)

    # 3. Solve steady-state velocity in closed toroidal slot:
    # dP_drive = (12 * eta * L / h^2) * v + 0.5 * rho * K_loss * v^2
    R_visc = (12.0 * eta_Pa_s * L_m) / (h_m ** 2)
    # Approximate laminar + minor-loss steady velocity
    v_m_s = dP_drive_Pa / R_visc
    # Apply inertial/minor-loss correction if Re > 1
    Re = (RHO_LC * v_m_s * h_m) / eta_Pa_s
    if Re > 1.0:
        # Quadratic solve: 0.5 * rho * 1.5 * v^2 + R_visc * v - dP_drive = 0
        a_q = 0.75 * RHO_LC
        v_m_s = (-R_visc + math.sqrt(R_visc ** 2 + 4.0 * a_q * dP_drive_Pa)) / (2.0 * a_q)

    if v_m_s < 0.01:
        return {"status": "FAIL_VISCOUS_STALL", "v_m_s": v_m_s, "dP_kPa": dP_drive_Pa / 1e3}

    # Transit time through active electrode zone (length L_elec = 0.1 * L_m)
    L_elec = 0.10 * L_m
    tau_transit_s = L_elec / v_m_s
    if tau_relax_s < 2.0 * tau_transit_s:
        return {"status": "FAIL_IONIC_SCREENING", "tau_relax": tau_relax_s, "tau_tr": tau_transit_s}

    # 4. Thermal regeneration check: in cold leg (length 0.45 * L_m), fluid must cool back < T_NF
    # Thermal diffusion time across half-gap h/2: tau_th = (h/2)^2 / alpha_th
    alpha_th = K_LC / (RHO_LC * CP_LC)
    tau_th_s = ((0.5 * h_m) ** 2) / alpha_th
    tau_cold_s = (0.45 * L_m) / v_m_s
    if tau_cold_s < 0.8 * tau_th_s:
        return {"status": "FAIL_THERMAL_SATURATION", "tau_cold": tau_cold_s, "tau_th": tau_th_s}

    # 5. Power, Joule loss, and Carnot efficiency audit
    # Load fraction: extract 50% of dP_drive into external kinetic load (turbine/rotor)
    dP_load_Pa = 0.5 * dP_drive_Pa
    v_loaded = 0.5 * v_m_s
    vol_flow_m3_s = v_loaded * h_m * w_m
    P_mech_W = dP_load_Pa * vol_flow_m3_s

    # Thermal heat input rate (W)
    mass_flow_kg_s = RHO_LC * vol_flow_m3_s
    Q_in_W = mass_flow_kg_s * (CP_LC * delta_T_K + LATENT_NF_J_KG)

    # Joule heating inside electrode zone
    P_joule_W = sigma_S_m * (E_V_m ** 2) * (L_elec * h_m * w_m)
    if P_joule_W > 0.25 * P_mech_W:
        return {"status": "FAIL_JOULE_PARASITIC", "P_joule": P_joule_W, "P_mech": P_mech_W}

    eta_mech = (P_mech_W - P_joule_W) / max(1e-12, Q_in_W)
    T_C = T_NF_K - 0.5 * delta_T_K
    T_H = T_NF_K + 0.5 * delta_T_K
    eta_carnot = 1.0 - (T_C / T_H)

    if eta_mech <= 0.0 or eta_mech >= eta_carnot:
        return {"status": "FAIL_THERMODYNAMIC_BOUND"}

    # Active fluid volume power density (W / L)
    vol_active_m3 = L_m * h_m * w_m
    power_density_W_L = (P_mech_W - P_joule_W) / (vol_active_m3 * 1000.0)

    if power_density_W_L < 5.0:
        return {"status": "FAIL_LOW_POWER_DENSITY", "power_W_L": power_density_W_L}

    return {
        "status": "SUCCESS_NF_ENGINE",
        "power_density_W_L": power_density_W_L,
        "eta_mech_pct": eta_mech * 100.0,
        "eta_carnot_pct": eta_carnot * 100.0,
        "carnot_frac_pct": (eta_mech / eta_carnot) * 100.0,
        "dP_drive_kPa": dP_drive_Pa / 1e3,
        "v_loaded_m_s": v_loaded,
        "gap_h_um": gap_h_um,
        "loop_L_mm": loop_L_mm,
        "E_MV_m": E_field_MV_m,
        "delta_T_K": delta_T_K,
        "P_s_C_m2": P_s_C_m2,
        "eta_Pa_s": eta_Pa_s,
    }


def run_simulation_sweep(num_trials: int = 10000, seed: int = 20261201) -> None:
    rng = random.Random(seed)
    t0 = time.perf_counter()

    counts: Dict[str, int] = {
        "SUCCESS_NF_ENGINE": 0,
        "FAIL_FIELD_LOCKED_NF": 0,
        "FAIL_VISCOUS_STALL": 0,
        "FAIL_IONIC_SCREENING": 0,
        "FAIL_THERMAL_SATURATION": 0,
        "FAIL_JOULE_PARASITIC": 0,
        "FAIL_THERMODYNAMIC_BOUND": 0,
        "FAIL_LOW_POWER_DENSITY": 0,
    }

    best: Dict[str, Any] = {}
    best_score = -1.0
    powers: List[float] = []
    effs: List[float] = []

    for trial_id in range(1, num_trials + 1):
        res = evaluate_nf_engine_trial(
            gap_h_um=rng.uniform(50.0, 400.0),
            loop_L_mm=rng.uniform(10.0, 80.0),
            E_field_MV_m=rng.uniform(0.5, 4.0),
            delta_T_K=rng.uniform(5.0, 35.0),
            P_s_C_m2=rng.uniform(0.03, 0.06),
            eta_Pa_s=rng.uniform(0.03, 0.25),
            sigma_S_m=10.0 ** rng.uniform(-9.0, -5.5),
        )
        st = res["status"]
        counts[st] = counts.get(st, 0) + 1
        if st == "SUCCESS_NF_ENGINE":
            powers.append(res["power_density_W_L"])
            effs.append(res["carnot_frac_pct"])
            score = res["power_density_W_L"] * res["carnot_frac_pct"]
            if score > best_score:
                best_score = score
                best = {**res, "trial_id": trial_id}

    elapsed = time.perf_counter() - t0
    print("=" * 72)
    print("AI Edison In Silico Sweep: EXP-20261201-018 (Vector 95 N_F Engine)")
    print("=" * 72)
    print(f"Total Trials: {num_trials} | Elapsed: {elapsed:.3f} s")
    print("-" * 72)
    for k, v in counts.items():
        if v > 0:
            pct = 100.0 * v / num_trials
            print(f"  {k:<26}: {v:5d} ({pct:5.2f}%)")
    if powers:
        powers.sort()
        effs.sort()
        print("-" * 72)
        print(f"Viable Median Power Density : {powers[len(powers)//2]:.1f} W/L")
        print(f"Viable Median Carnot Frac   : {effs[len(effs)//2]:.2f}% of Carnot")
        print("-" * 72)
        print(f"Top Champion (Trial #{best['trial_id']}):")
        print(f"  Specific Power Density : {best['power_density_W_L']:.1f} W/L")
        print(f"  Thermal Efficiency     : {best['eta_mech_pct']:.2f}% ({best['carnot_frac_pct']:.1f}% of Carnot {best['eta_carnot_pct']:.2f}%)")
        print(f"  Dielectric Drive Press : {best['dP_drive_kPa']:.1f} kPa")
        print(f"  Loaded Flow Velocity   : {best['v_loaded_m_s']:.2f} m/s")
        print(f"  Gap / Loop Length      : {best['gap_h_um']:.1f} um / {best['loop_L_mm']:.1f} mm")
        print(f"  E-Field / Delta T      : {best['E_MV_m']:.2f} MV/m / {best['delta_T_K']:.1f} K")
    print("=" * 72)


if __name__ == "__main__":
    trials = 10000
    if len(sys.argv) > 1:
        try:
            trials = int(sys.argv[1])
        except ValueError:
            pass
    run_simulation_sweep(trials)
