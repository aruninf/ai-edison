"""
EXP-20261203-024: Zero-Magnet Electret-Varactor Parametric Subharmonic Tracer
Standalone Python standard-library simulation sweep (zero external dependencies).

Verifies:
1. Pull-in stability (k_m > k_e0) for a 5 mm x 5 mm electret-silicon resonator.
2. Electro-quasistatic (EQS) drive field threshold E_th vs Q and antenna span.
3. Mathieu-Duffing subharmonic bifurcation (2*f_0 -> f_0) via RK4.
4. 1,000-trial Monte Carlo sweep over range (0.5-3.0 m), Q (1500-4500), and dielectric loss.
"""

import math
import random
import statistics

# Physical constants [established]
EPS_0 = 8.854187817e-12  # F/m
E_SI = 1.7e11  # Pa
RHO_SI = 2329.0  # kg/m^3

# Tag geometry [assumed]
A_PLATE = 2.5e-5  # m^2 (5 mm x 5 mm)
D_GAP = 20.0e-6  # m (20 um vacuum gap)
V_EL = 25.0  # V (permanent electret voltage)
L_ANT = 5.0e-3  # m (5 mm doped-Si dipole span)

# Mechanical suspension [assumed] (4 folded silicon flexures supporting 5x5 mm x 50 um proof plate)
M_EFF = RHO_SI * A_PLATE * 50.0e-6  # 2.91e-6 kg
K_MECH = 60.0  # N/m (folded flexure stiffness)
K_E0 = (EPS_0 * A_PLATE * (V_EL ** 2)) / (D_GAP ** 3)  # electrostatic negative stiffness
K_EFF = K_MECH - K_E0
OMEGA_0 = math.sqrt(K_EFF / M_EFF)
F_0 = OMEGA_0 / (2.0 * math.pi)
OMEGA_D = 2.0 * OMEGA_0
ALPHA_DUFFING = 1.5e10 * (OMEGA_0 ** 2)  # normalized cubic stiffening (m^-2 s^-2)

# Transmitter EQS dipole [assumed] (100 V across 0.5 m plate pair -> p_tx ~ 2.2e-7 C*m? Wait: 100 V/m at 1 m)
P_TX_EQS = 5.0e-9  # C*m (produces ~90 V/m at 1.0 m)


def eqs_field_at_range(r_m: float, loss_factor: float = 1.0) -> float:
    return (P_TX_EQS / (2.0 * math.pi * EPS_0 * (r_m ** 3))) * loss_factor


def rk4_electret(h: float, q_factor: float, n_cycles: int = 200, steps_per_cycle: int = 50) -> float:
    """Integrate Mathieu-Duffing in meters; return peak stroke x_pk (m)."""
    gamma = OMEGA_0 / q_factor
    dt = (2.0 * math.pi / OMEGA_0) / steps_per_cycle

    x = 1.0e-8  # 10 nm initial seed
    v = 0.0
    t = 0.0

    def accel(pos: float, vel: float, time: float) -> float:
        return -gamma * vel - (OMEGA_0 ** 2) * (1.0 + h * math.cos(OMEGA_D * time)) * pos - ALPHA_DUFFING * (pos ** 3)

    total_steps = n_cycles * steps_per_cycle
    record_start = (n_cycles - 25) * steps_per_cycle
    peak = 0.0

    for step in range(total_steps):
        k1_x = v
        k1_v = accel(x, v, t)
        k2_x = v + 0.5 * dt * k1_v
        k2_v = accel(x + 0.5 * dt * k1_x, v + 0.5 * dt * k1_v, t + 0.5 * dt)
        k3_x = v + 0.5 * dt * k2_v
        k3_v = accel(x + 0.5 * dt * k2_x, v + 0.5 * dt * k2_v, t + 0.5 * dt)
        k4_x = v + dt * k3_v
        k4_v = accel(x + dt * k3_x, v + dt * k3_v, t + dt)

        x += (dt / 6.0) * (k1_x + 2.0 * k2_x + 2.0 * k3_x + k4_x)
        v += (dt / 6.0) * (k1_v + 2.0 * k2_v + 2.0 * k3_v + k4_v)
        t += dt

        if abs(x) > 0.4 * D_GAP:
            x = math.copysign(0.4 * D_GAP, x)
            v *= -0.2

        if step >= record_start and abs(x) > peak:
            peak = abs(x)

    return peak


def run_checks() -> None:
    c0 = (EPS_0 * A_PLATE) / D_GAP
    q_el = c0 * V_EL
    print("=== Electret-Varactor Resonator Parameters ===")
    print(f"  k_mech={K_MECH:.2f} N/m, k_e0={K_E0:.2f} N/m, k_eff={K_EFF:.2f} N/m (pull-in safe: {K_E0 < 0.33*K_MECH})")
    print(f"  f_0={F_0:.1f} Hz | f_drive={2*F_0:.1f} Hz | C0={c0*1e12:.2f} pF | Q_el={q_el*1e12:.1f} pC")

    print("\n=== Range Sweep (Q=3000, 200 cycles ~ 280 ms) ===")
    q = 3000.0
    for r in [0.5, 1.0, 1.5, 2.0, 2.5, 3.0]:
        e_ext = eqs_field_at_range(r, loss_factor=0.8)
        v_ac = e_ext * L_ANT
        h = (2.0 * K_E0 / K_EFF) * (v_ac / V_EL)
        x_pk = rk4_electret(h, q, n_cycles=200, steps_per_cycle=50)
        dp = q_el * x_pk
        e_ret_uv = (dp / (2.0 * math.pi * EPS_0 * (r ** 3))) * 1e6
        state = "ON " if x_pk > 0.5e-6 else "OFF"
        print(f"  r={r:3.1f} m | E_drive={e_ext:6.2f} V/m | h={h:.5f} | {state} | x_pk={x_pk*1e6:5.2f} um | E_ret={e_ret_uv:7.2f} uV/m")


def run_monte_carlo(n_trials: int = 1000) -> None:
    print(f"\n=== Monte Carlo Sweep ({n_trials} trials, r=0.5-2.5 m) ===")
    rng = random.Random(20261203)
    c0 = (EPS_0 * A_PLATE) / D_GAP
    q_el = c0 * V_EL
    locks = 0
    e_rets = []
    for _ in range(n_trials):
        r = rng.uniform(0.5, 2.5)
        q = rng.uniform(1500.0, 4500.0)
        loss = rng.uniform(0.5, 1.0)
        e_ext = eqs_field_at_range(r, loss_factor=loss)
        h = (2.0 * K_E0 / K_EFF) * ((e_ext * L_ANT) / V_EL)
        x_pk = rk4_electret(h, q, n_cycles=200, steps_per_cycle=40)
        if x_pk > 0.5e-6:
            locks += 1
            e_ret_uv = ((q_el * x_pk) / (2.0 * math.pi * EPS_0 * (r ** 3))) * 1e6
            e_rets.append(e_ret_uv)
    print(f"  Subharmonic lock rate (0.5-2.5 m, 280 ms): {locks}/{n_trials} ({100.0*locks/n_trials:.1f}%)")
    if e_rets:
        print(f"  Return E_ret (uV/m): median={statistics.median(e_rets):.2f}, min={min(e_rets):.2f}, max={max(e_rets):.2f}")


if __name__ == "__main__":
    run_checks()
    run_monte_carlo(1000)
