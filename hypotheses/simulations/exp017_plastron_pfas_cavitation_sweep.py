#!/usr/bin/env python3
"""
AI Edison In Silico Simulation Sweep: EXP-20261201-017
Minnaert-Resonant Cassie-Baxter Plastron Cavitation for Surfactant-Targeted PFAS Cleavage (Vector 94)

Coupled Acoustic-Thermal-Pyrolysis Solver:
1. Minnaert resonance of surface-pinned Cassie-Baxter air menisci (R_0 in 1-20 um)
2. Viscous + thermal + acoustic radiation damping Q-factor and effective pressure gain
3. Thermal Peclet audit (ell_th = sqrt(alpha_gas * tau_collapse)) transitioning gamma_eff from 1.4 (adiabatic) to 1.0 (isothermal)
4. Peak collapse temperature T_peak and Arrhenius C-C/C-F cleavage yield for adsorbed PFAS
5. Anti-bulk-cavitation guard (P_a <= 0.45 MPa) and specific energy audit (kWh/m^3)

Pure Python standard library (zero external dependencies).
"""

import math
import random
import sys
import time
from typing import Any, Dict, List

# Physical constants [established]
P_AMB_PA = 101325.0         # Ambient pressure (Pa)
T_AMB_K = 298.15            # Ambient water temperature (K)
RHO_L = 997.0               # Water density (kg/m^3)
MU_L = 8.9e-4               # Water dynamic viscosity (Pa*s)
SIGMA_W = 0.072             # Surface tension of water (N/m)
C_SOUND_L = 1497.0          # Speed of sound in water (m/s)
GAMMA_AIR = 1.40            # Adiabatic index of diatomic air
ALPHA_AIR = 2.2e-5          # Thermal diffusivity of air (m^2/s)
K_B = 1.380649e-23          # Boltzmann constant (J/K)
E_CHARGE = 1.602176634e-19  # Elementary charge (C)

# PFAS pyrolysis kinetics [assumed / literature-order]
EA_PFAS_EV = 2.95           # Rate-limiting C-C / desulfonation / defluorination barrier (eV)
NU_ATTEMPT = 1.0e13         # Attempt frequency (s^-1)


def evaluate_plastron_trial(
    R0_um: float,
    P_acoustic_MPa: float,
    freq_detune: float,
    cavity_pitch_um: float,
    flow_vel_m_s: float,
) -> Dict[str, Any]:
    """Evaluate a single Monte Carlo configuration of the plastron cavitation reactor."""
    R0_m = R0_um * 1e-6
    P_a_Pa = P_acoustic_MPa * 1e6

    # Guard against bulk cavitation wasting energy away from the surface
    if P_a_Pa > 0.45e6:
        return {"status": "FAIL_BULK_CAVITATION"}

    # Effective equilibrium gas pressure including Laplace tension
    P_eq = P_AMB_PA + (2.0 * SIGMA_W / R0_m)

    # Minnaert resonance frequency (Hz)
    f_M = (1.0 / (2.0 * math.pi * R0_m)) * math.sqrt((3.0 * GAMMA_AIR * P_eq) / RHO_L)
    f_drive = f_M * freq_detune
    omega = 2.0 * math.pi * f_drive

    # Damping terms (viscous + acoustic radiation)
    delta_visc = (4.0 * MU_L) / (RHO_L * omega * (R0_m ** 2))
    delta_rad = (omega * R0_m) / C_SOUND_L
    delta_tot = delta_visc + delta_rad + 0.03  # 0.03 thermal damping floor

    # Resonant pressure amplification at cavity meniscus
    detune_sq = (1.0 - (f_drive / f_M) ** 2) ** 2
    gain = 1.0 / math.sqrt(detune_sq + (delta_tot * (f_drive / f_M)) ** 2)
    P_drive_eff = P_a_Pa * min(gain, 12.0)

    # Expansion ratio R_max / R_0 (Rayleigh-Plesset inertia-limited estimate)
    overdrive = P_drive_eff / P_eq
    if overdrive < 1.15:
        return {"status": "FAIL_NO_COLLAPSE", "overdrive": overdrive}

    # Bounded expansion and collapse compression ratio
    R_max_ratio = 1.0 + 0.85 * math.sqrt(overdrive - 1.0)
    comp_ratio = min(14.0, (R_max_ratio ** 1.35) * (1.0 + 0.35 * overdrive))

    # Thermal Peclet audit: collapse time tau_col ~ 0.12 / f_drive
    tau_col_s = 0.12 / f_drive
    ell_th_m = math.sqrt(ALPHA_AIR * tau_col_s)
    Pe_th = R0_m / ell_th_m

    # Smooth transition from isothermal (gamma=1.0) to adiabatic (gamma=1.4)
    adiabatic_frac = (Pe_th ** 2) / (1.0 + Pe_th ** 2)
    gamma_eff = 1.0 + (GAMMA_AIR - 1.0) * adiabatic_frac

    T_peak_K = T_AMB_K * (comp_ratio ** (3.0 * (gamma_eff - 1.0)))
    if T_peak_K < 2200.0:
        return {"status": "FAIL_ISOTHERMAL_QUENCH", "T_peak_K": T_peak_K, "Pe_th": Pe_th}

    # Arrhenius PFAS cleavage fraction per collapse hot-spot dwell (~2 ns)
    tau_hot_s = 2.0e-9
    k_pyro = NU_ATTEMPT * math.exp(-(EA_PFAS_EV * E_CHARGE) / (K_B * T_peak_K))
    p_cleave_cycle = 1.0 - math.exp(-k_pyro * tau_hot_s)

    if p_cleave_cycle < 0.05:
        return {"status": "FAIL_LOW_PYROLYSIS", "T_peak_K": T_peak_K}

    # Acoustic intensity delivered to surface (W/m^2)
    # Only the surface boundary layer (~100 um) is energized; reactor channel height h_ch = 200 um
    Z_water = RHO_L * C_SOUND_L
    I_ac_W_m2 = (P_a_Pa ** 2) / (2.0 * Z_water)
    # Duty cycle 10% pulsed burst to allow PFAS re-adsorption & heat rejection
    duty = 0.10
    I_avg_W_m2 = I_ac_W_m2 * duty

    if I_avg_W_m2 > 15000.0:
        return {"status": "FAIL_EXCESS_POWER", "I_avg_W_m2": I_avg_W_m2}

    # Effective removal rate per pass in a 5 cm long, 200 um tall microchannel
    L_reactor_m = 0.05
    h_channel_m = 2.0e-4
    tau_res_s = L_reactor_m / flow_vel_m_s

    # Surface coverage factor: cavities occupy pi*R0^2 / pitch^2
    if cavity_pitch_um < 2.5 * R0_um:
        return {"status": "FAIL_GEOMETRY"}
    area_frac = (math.pi * (R0_um ** 2)) / (cavity_pitch_um ** 2)

    # Mass-transfer limited removal rate constant in 200 um channel
    # D_PFAS ~ 5e-10 m^2/s -> diffusion time to wall ~ h^2 / (4 D) ~ 20 s;
    # acoustic microstreaming mixes channel in ~0.5 s!
    k_mix_s = 1.5 * area_frac * p_cleave_cycle
    removal_frac = 1.0 - math.exp(-k_mix_s * tau_res_s)

    if removal_frac < 0.80:
        return {"status": "FAIL_LOW_REMOVAL", "removal_frac": removal_frac}

    # Specific energy (kWh / m^3 of treated water)
    vol_flux_m3_m2_s = flow_vel_m_s * (h_channel_m / L_reactor_m)
    spec_energy_kWh_m3 = (I_avg_W_m2 / 1000.0) / (vol_flux_m3_m2_s * 3600.0)

    if spec_energy_kWh_m3 > 15.0:
        return {"status": "FAIL_HIGH_ENERGY", "energy": spec_energy_kWh_m3}

    return {
        "status": "SUCCESS_PFAS_CLEAVAGE",
        "T_peak_K": T_peak_K,
        "Pe_th": Pe_th,
        "f_drive_MHz": f_drive / 1e6,
        "f_M_MHz": f_M / 1e6,
        "R0_um": R0_um,
        "P_a_MPa": P_acoustic_MPa,
        "removal_pct": removal_frac * 100.0,
        "spec_energy_kWh_m3": spec_energy_kWh_m3,
        "I_avg_W_m2": I_avg_W_m2,
        "cavity_pitch_um": cavity_pitch_um,
        "flow_vel_m_s": flow_vel_m_s,
    }


def run_simulation_sweep(num_trials: int = 10000, seed: int = 20261201) -> None:
    rng = random.Random(seed)
    t0 = time.perf_counter()

    counts: Dict[str, int] = {
        "SUCCESS_PFAS_CLEAVAGE": 0,
        "FAIL_BULK_CAVITATION": 0,
        "FAIL_NO_COLLAPSE": 0,
        "FAIL_ISOTHERMAL_QUENCH": 0,
        "FAIL_LOW_PYROLYSIS": 0,
        "FAIL_EXCESS_POWER": 0,
        "FAIL_GEOMETRY": 0,
        "FAIL_LOW_REMOVAL": 0,
        "FAIL_HIGH_ENERGY": 0,
    }

    best: Dict[str, Any] = {}
    best_score = -1.0
    energies: List[float] = []
    temps: List[float] = []

    for trial_id in range(1, num_trials + 1):
        R0_um = rng.uniform(0.8, 12.0)
        res = evaluate_plastron_trial(
            R0_um=R0_um,
            P_acoustic_MPa=rng.uniform(0.05, 0.45),
            freq_detune=rng.uniform(0.85, 1.15),
            cavity_pitch_um=rng.uniform(2.5 * R0_um, 5.0 * R0_um),
            flow_vel_m_s=rng.uniform(0.005, 0.05),
        )
        st = res["status"]
        counts[st] = counts.get(st, 0) + 1
        if st == "SUCCESS_PFAS_CLEAVAGE":
            energies.append(res["spec_energy_kWh_m3"])
            temps.append(res["T_peak_K"])
            score = res["removal_pct"] / max(0.05, res["spec_energy_kWh_m3"])
            if score > best_score:
                best_score = score
                best = {**res, "trial_id": trial_id}

    elapsed = time.perf_counter() - t0
    print("=" * 72)
    print("AI Edison In Silico Sweep: EXP-20261201-017 (Vector 94 PFAS Plastron)")
    print("=" * 72)
    print(f"Total Trials: {num_trials} | Elapsed: {elapsed:.3f} s")
    print("-" * 72)
    for k, v in counts.items():
        if v > 0:
            pct = 100.0 * v / num_trials
            print(f"  {k:<26}: {v:5d} ({pct:5.2f}%)")
    if energies:
        energies.sort()
        temps.sort()
        print("-" * 72)
        print(f"Viable Regime Median Energy : {energies[len(energies)//2]:.2f} kWh/m^3")
        print(f"Viable Regime Median T_peak : {temps[len(temps)//2]:,.0f} K")
        print("-" * 72)
        print(f"Top Champion (Trial #{best['trial_id']}):")
        print(f"  PFAS Removal (1-pass)  : {best['removal_pct']:.2f}%")
        print(f"  Specific Energy        : {best['spec_energy_kWh_m3']:.2f} kWh/m^3")
        print(f"  Peak Collapse Temp     : {best['T_peak_K']:,.0f} K (Pe_th = {best['Pe_th']:.2f})")
        print(f"  Minnaert / Drive Freq  : {best['f_M_MHz']:.2f} MHz / {best['f_drive_MHz']:.2f} MHz")
        print(f"  Meniscus Radius (R0)   : {best['R0_um']:.2f} um (Pitch {best['cavity_pitch_um']:.2f} um)")
        print(f"  Acoustic Pressure (Pa) : {best['P_a_MPa']:.3f} MPa (Avg {best['I_avg_W_m2']:.1f} W/m^2)")
    print("=" * 72)


if __name__ == "__main__":
    trials = 10000
    if len(sys.argv) > 1:
        try:
            trials = int(sys.argv[1])
        except ValueError:
            pass
    run_simulation_sweep(trials)
