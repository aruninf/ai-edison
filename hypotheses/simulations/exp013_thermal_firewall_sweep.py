#!/usr/bin/env python3
"""
10,000-Trial Monte Carlo & Boundary-Value Sweep for EXP-20261130-013:
Load-Bypassing Snap-Retracting Vacuum-Gap Thermal Firewall (LBSR-VTF).

Zero external dependencies (Python standard library only).
"""

import math
import random
import statistics
import time

# Physical constants [established]
SIGMA_SB = 5.670374419e-8  # Stefan-Boltzmann constant [W/(m^2*K^4)]
K_B = 1.380649e-23         # Boltzmann constant [J/K]

# Material properties [established]
K_CU = 385.0               # Copper thermal conductivity [W/(m*K)]
K_ZRO2 = 2.0               # YSZ zirconia thermal conductivity [W/(m*K)]
SIGMA_C_ZRO2 = 2000.0e6    # YSZ compressive strength [Pa]
ALPHA_SKIN = 1.1e-4        # Copper-clad skin thermal diffusivity [m^2/s]
ALPHA_BIMORPH = 5.5e-6     # Invar/MnCuNi bimorph thermal diffusivity [m^2/s]
T_SKIN = 50.0e-6           # Outer foil skin thickness [m]

# Nitrogen free-molecular gas conduction prefactor at 300-600 K:
# h_fm = alpha_acc * ((gamma+1)/(gamma-1)) * sqrt(R_g / (8*pi*T_m)) * P_vac
# For N2 (gamma=1.4, M=0.028 kg/mol, alpha_acc=0.8, T_m=598 K):
# prefactor ~ 0.145 W/(m^2*K*Pa)
FM_N2_COEFF = 0.145        # [W/(m^2*K*Pa)]


def evaluate_trial(rng: random.Random) -> dict:
    # Sample design and operating parameters
    p_mm = rng.uniform(3.0, 5.0)
    h_cav_mm = rng.uniform(0.50, 0.90)
    f_pillar = rng.uniform(0.005, 0.020)
    p_pack_kpa = rng.uniform(50.0, 250.0)
    t_b_um = rng.uniform(35.0, 65.0)
    d_alpha_ppm = rng.uniform(20.0, 26.0)
    dT_trip = rng.uniform(75.0, 105.0)
    f_shunt = rng.uniform(0.15, 0.35)
    rc_cgs = rng.uniform(0.05, 0.25)  # K*cm^2/W
    p_vac_pa = rng.uniform(0.1, 5.0)
    eps = rng.uniform(0.03, 0.08)

    # Convert to SI
    p = p_mm * 1e-3
    h_cav = h_cav_mm * 1e-3
    p_pack = p_pack_kpa * 1e3
    t_b = t_b_um * 1e-6
    d_alpha = d_alpha_ppm * 1e-6
    L_b = 0.80 * p
    rc_si = rc_cgs * 1e-4  # K*m^2/W

    # 1. Pillar compressive stress under pack clamping
    sigma_p_mpa = (p_pack / f_pillar) / 1e6

    # 2. Snap-through retraction stroke (pre-buckled bistable arch: 2x free deflection)
    delta_kappa = (3.0 * d_alpha * dT_trip) / (2.0 * t_b)
    delta_snap_um = 2.0 * (delta_kappa * (L_b ** 2) / 8.0) * 1e6

    # 3. Thermal diffusion response time across skin + bimorph
    tau_th_ms = ((T_SKIN ** 2) / ALPHA_SKIN + (t_b ** 2) / ALPHA_BIMORPH) * 1e3

    # 4. ON-state conductance (solid Cu shunt + Indium/compliant interface + parallel pillar)
    r_shunt_solid = h_cav / (K_CU * f_shunt)
    r_shunt_contact = rc_si / f_shunt
    u_shunt_on = 1.0 / (r_shunt_solid + r_shunt_contact)
    u_pillar = (f_pillar * K_ZRO2) / h_cav
    u_on = u_shunt_on + u_pillar

    # 5. OFF-state conductance at 600 C runaway (T_h = 873 K, T_c = 323 K)
    T_h = 873.15
    T_c = 323.15
    eps_eff = eps / (2.0 - eps)
    q_rad = eps_eff * SIGMA_SB * (T_h ** 4 - T_c ** 4)
    u_rad = q_rad / (T_h - T_c)

    # Free-molecular gas conduction across retracted vacuum gap
    u_gas = FM_N2_COEFF * p_vac_pa

    u_off = u_pillar + u_rad + u_gas
    switch_ratio = u_on / u_off

    # Effective thermal conductivities over total sheet thickness (h_cav + 2*T_SKIN)
    h_total = h_cav + 2.0 * T_SKIN
    k_eff_on = u_on * h_total
    k_eff_off = u_off * h_total

    viable = (
        sigma_p_mpa <= 100.0
        and delta_snap_um >= 120.0
        and tau_th_ms <= 5.0
        and u_on >= 10000.0
        and u_off <= 50.0
        and switch_ratio >= 300.0
    )

    return {
        "viable": viable,
        "p_mm": p_mm,
        "h_cav_mm": h_cav_mm,
        "f_pillar": f_pillar,
        "p_pack_kpa": p_pack_kpa,
        "t_b_um": t_b_um,
        "d_alpha_ppm": d_alpha_ppm,
        "dT_trip": dT_trip,
        "f_shunt": f_shunt,
        "rc_cgs": rc_cgs,
        "p_vac_pa": p_vac_pa,
        "eps": eps,
        "sigma_p_mpa": sigma_p_mpa,
        "delta_snap_um": delta_snap_um,
        "tau_th_ms": tau_th_ms,
        "u_on": u_on,
        "u_off": u_off,
        "switch_ratio": switch_ratio,
        "k_eff_on": k_eff_on,
        "k_eff_off": k_eff_off,
    }


def main() -> None:
    t0 = time.perf_counter()
    rng = random.Random(20261130)
    n_trials = 10000
    results = [evaluate_trial(rng) for _ in range(n_trials)]
    elapsed = time.perf_counter() - t0

    viable = [r for r in results if r["viable"]]
    best = max(viable, key=lambda r: r["switch_ratio"])

    print(f"EXP-20261130-013 Simulation Sweep: {n_trials} trials in {elapsed:.3f} s")
    print(f"Viable regimes: {len(viable)} / {n_trials} ({100.0 * len(viable) / n_trials:.2f}%)")
    if viable:
        print(f"Viable median U_on: {statistics.median(r['u_on'] for r in viable):.1f} W/(m^2*K)")
        print(f"Viable median U_off (600 C): {statistics.median(r['u_off'] for r in viable):.2f} W/(m^2*K)")
        print(f"Viable median switching ratio: {statistics.median(r['switch_ratio'] for r in viable):.1f}x")
        print(f"Viable median snap stroke: {statistics.median(r['delta_snap_um'] for r in viable):.1f} um")
        print(f"Viable median response time: {statistics.median(r['tau_th_ms'] for r in viable):.2f} ms")
        print("--- Top Discovered Champion ---")
        print(f"Switching Ratio: {best['switch_ratio']:.1f}x")
        print(f"U_on: {best['u_on']:.1f} W/(m^2*K) (k_eff_on = {best['k_eff_on']:.2f} W/(m*K))")
        print(f"U_off (600 C): {best['u_off']:.2f} W/(m^2*K) (k_eff_off = {best['k_eff_off']:.4f} W/(m*K))")
        print(f"Snap stroke: {best['delta_snap_um']:.1f} um | Response time: {best['tau_th_ms']:.2f} ms")
        print(f"Pillar stress: {best['sigma_p_mpa']:.1f} MPa (at P_pack = {best['p_pack_kpa']:.1f} kPa)")
        print(
            f"Geometry: p={best['p_mm']:.2f} mm, h_cav={best['h_cav_mm']:.2f} mm, "
            f"f_pillar={best['f_pillar']*100:.2f}%, t_b={best['t_b_um']:.1f} um, "
            f"f_shunt={best['f_shunt']*100:.1f}%, R_c={best['rc_cgs']:.3f} K*cm^2/W, "
            f"P_vac={best['p_vac_pa']:.2f} Pa, eps={best['eps']:.3f}"
        )


if __name__ == "__main__":
    main()
