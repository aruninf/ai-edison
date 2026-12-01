#!/usr/bin/env python3
"""
AI Edison In Silico Simulation Sweep: EXP-20261201-019
Retarded-Dipole Nonlinear-Dielectric Impulse Engine (Vector 96 - Speculation License)

Coupled Retarded-Electrodynamic & Torsion-Balance Artifact Solver:
1. Computes standard far-field asymmetric photon thrust F_std = eta_dir * P_rad / c [established]
2. Computes peak retarded near-field Lorentz/polarization force F_near (oscillatory in std Maxwell)
3. Audits classic torsion-balance false positives:
   - Asymmetric thermal radiation / outgassing force F_therm
   - Stray DC/AC busbar geomagnetic Lorentz force F_bus
4. Evaluates detectability of any [SPECULATION] anomalous thrust F_anom > 10 * F_std
   above thermal/Lorentz artifact noise on a 10 nN vacuum torsion balance.

Pure Python standard library (zero external dependencies).
"""

import math
import random
import sys
import time
from typing import Any, Dict, List

# Physical constants [established]
C_LIGHT = 2.99792458e8      # Speed of light (m/s)
MU_0 = 4.0e-7 * math.pi     # Vacuum permeability (H/m)
EPS_0 = 8.854187817e-12     # Vacuum permittivity (F/m)
B_EARTH_T = 5.0e-5          # Ambient geomagnetic field (T)
SIGMA_SB = 5.670374e-8      # Stefan-Boltzmann constant (W/(m^2*K^4))


def evaluate_retarded_dipole_trial(
    separation_d_m: float,
    freq_MHz: float,
    P_in_W: float,
    Q_cavity: float,
    rect_asym_spec: float,
    shield_factor: float,
    delta_T_housing_K: float,
) -> Dict[str, Any]:
    """Evaluate standard photon thrust vs [SPECULATION] anomalous thrust and artifacts."""
    f_Hz = freq_MHz * 1e6
    omega = 2.0 * math.pi * f_Hz
    lam_m = C_LIGHT / f_Hz
    tau_ret_s = separation_d_m / C_LIGHT

    # Retarded phase angle theta_ret = omega * d / c
    theta_ret = omega * tau_ret_s
    phase_factor = abs(math.sin(theta_ret))

    # 1. Standard Maxwell far-field photon thrust ceiling [established]
    # Even with 30% directional asymmetry, F_std <= 0.30 * P_in / c
    F_std_N = 0.30 * (P_in_W / C_LIGHT)

    # 2. Peak oscillatory near-field retarded force (reactive, averages to 0 in linear Maxwell)
    # Effective circulating reactive current I_circ ~ sqrt(Q * P_in / Z_0)
    Z_0 = 376.73
    I_circ = math.sqrt((Q_cavity * P_in_W) / Z_0)
    L_eff = min(0.10, 0.25 * lam_m)
    F_near_peak_N = (MU_0 * (I_circ ** 2) * (L_eff ** 2)) / (4.0 * math.pi * (separation_d_m ** 2)) * phase_factor

    # 3. [SPECULATION] Hypothetical nonlinear-dielectric rectification fraction
    # Standard physics: rect_asym_spec = 0 (strictly F <= F_std).
    # Speculation test: if 1e-4 to 1e-2 of F_near_peak is rectified via vacuum/ZPF recoil:
    F_spec_N = F_near_peak_N * rect_asym_spec

    # 4. Torsion-balance false-positive artifacts [established]
    # (a) Asymmetric thermal radiation recoil from housing temperature gradient
    A_housing = 0.02  # m^2
    T_base = 300.0
    dP_therm_W = 4.0 * SIGMA_SB * (T_base ** 3) * delta_T_housing_K * A_housing * 0.5
    F_therm_N = dP_therm_W / C_LIGHT

    # (b) Unshielded stray busbar Lorentz force in Earth's magnetic field
    I_dc_bus = P_in_W / 24.0  # 24V DC feed
    F_bus_N = (I_dc_bus * 0.05 * B_EARTH_T) / shield_factor

    F_artifact_N = F_therm_N + F_bus_N
    noise_floor_N = 1.0e-8  # 10 nN torsion balance floor

    # Clean experimental window requires:
    # (1) Artifacts < 0.2 * F_spec (signal clearly above systematic error)
    # (2) F_spec > 10 * F_std (clearly exceeds standard photon rocket)
    # (3) F_spec > 5 * noise_floor_N
    if F_spec_N < 5.0 * noise_floor_N:
        return {"status": "FAIL_BELOW_NOISE_FLOOR", "F_spec_uN": F_spec_N * 1e6}

    if F_spec_N < 10.0 * F_std_N:
        return {"status": "FAIL_INDISTINGUISHABLE_FROM_PHOTON", "F_spec_uN": F_spec_N * 1e6, "F_std_uN": F_std_N * 1e6}

    if F_artifact_N > 0.20 * F_spec_N:
        return {"status": "FAIL_ARTIFACT_DOMINATED", "F_art_uN": F_artifact_N * 1e6, "F_spec_uN": F_spec_N * 1e6}

    return {
        "status": "TESTABLE_SPECULATION_WINDOW",
        "F_spec_uN": F_spec_N * 1e6,
        "F_std_uN": F_std_N * 1e6,
        "F_near_peak_uN": F_near_peak_N * 1e6,
        "F_artifact_uN": F_artifact_N * 1e6,
        "SNR_vs_artifact": F_spec_N / max(1e-12, F_artifact_N),
        "ratio_vs_photon": F_spec_N / max(1e-12, F_std_N),
        "d_m": separation_d_m,
        "freq_MHz": freq_MHz,
        "P_in_W": P_in_W,
        "Q_cavity": Q_cavity,
    }


def run_simulation_sweep(num_trials: int = 10000, seed: int = 20261201) -> None:
    rng = random.Random(seed)
    t0 = time.perf_counter()

    counts: Dict[str, int] = {
        "TESTABLE_SPECULATION_WINDOW": 0,
        "FAIL_BELOW_NOISE_FLOOR": 0,
        "FAIL_INDISTINGUISHABLE_FROM_PHOTON": 0,
        "FAIL_ARTIFACT_DOMINATED": 0,
    }

    best: Dict[str, Any] = {}
    best_snr = -1.0

    for trial_id in range(1, num_trials + 1):
        res = evaluate_retarded_dipole_trial(
            separation_d_m=rng.uniform(0.03, 0.30),
            freq_MHz=rng.uniform(100.0, 2400.0),
            P_in_W=rng.uniform(20.0, 500.0),
            Q_cavity=rng.uniform(50.0, 2000.0),
            rect_asym_spec=10.0 ** rng.uniform(-4.0, -2.0),
            shield_factor=rng.uniform(10.0, 1000.0),
            delta_T_housing_K=rng.uniform(0.5, 15.0),
        )
        st = res["status"]
        counts[st] = counts.get(st, 0) + 1
        if st == "TESTABLE_SPECULATION_WINDOW":
            if res["SNR_vs_artifact"] > best_snr:
                best_snr = res["SNR_vs_artifact"]
                best = {**res, "trial_id": trial_id}

    elapsed = time.perf_counter() - t0
    print("=" * 72)
    print("AI Edison In Silico Sweep: EXP-20261201-019 (Vector 96 Speculation Audit)")
    print("=" * 72)
    print(f"Total Trials: {num_trials} | Elapsed: {elapsed:.3f} s")
    print("-" * 72)
    for k, v in counts.items():
        pct = 100.0 * v / num_trials
        print(f"  {k:<34}: {v:5d} ({pct:5.2f}%)")
    if best:
        print("-" * 72)
        print(f"Cleanest Falsification Window (Trial #{best['trial_id']}):")
        print(f"  [SPECULATION] Target F_spec : {best['F_spec_uN']:.2f} uN ({best['ratio_vs_photon']:.1f}x photon)")
        print(f"  Standard Photon Ceiling     : {best['F_std_uN']:.3f} uN")
        print(f"  Peak Reactive Near-Field    : {best['F_near_peak_uN']:.1f} uN")
        print(f"  Thermal+Busbar Artifacts    : {best['F_artifact_uN']:.3f} uN (SNR = {best['SNR_vs_artifact']:.1f}x)")
        print(f"  Dipole Gap / Frequency      : {best['d_m']*100:.1f} cm @ {best['freq_MHz']:.1f} MHz")
        print(f"  Input Power / Cavity Q      : {best['P_in_W']:.1f} W / Q = {best['Q_cavity']:.0f}")
    print("=" * 72)


if __name__ == "__main__":
    trials = 10000
    if len(sys.argv) > 1:
        try:
            trials = int(sys.argv[1])
        except ValueError:
            pass
    run_simulation_sweep(trials)
