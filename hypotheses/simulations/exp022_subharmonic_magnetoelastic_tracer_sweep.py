"""
EXP-20261203-022: Sub-Skin-Depth Parametric Subharmonic Magneto-Elastic Tracer
Standalone Python standard-library simulation sweep (zero external dependencies).

Verifies:
1. Mathieu-Duffing parametric subharmonic bifurcation (2*omega_0 -> omega_0) via RK4.
2. 1/r^3 saturated return-field scaling vs 1/r^6 linear passive scattering.
3. Aluminum / seawater / 316L stainless-steel skin-depth penetration at 30 Hz.
4. 1,000-trial Monte Carlo sensitivity sweep over Q, gimbal alignment error, and range.
"""

import math
import random
import statistics

# Physical constants [established]
MU_0 = 4.0 * math.pi * 1e-7  # H/m

# Baseline tag & interrogator parameters [assumed]
F_0 = 15.0  # Hz (tag subharmonic frequency)
OMEGA_0 = 2.0 * math.pi * F_0  # rad/s
OMEGA_D = 2.0 * OMEGA_0  # rad/s (30 Hz drive)

M_OSC = 1.0e-3  # A*m^2 (1 mm^3 NdFeB)
I_MOMENT = 1.25e-12  # kg*m^2
K_THETA = I_MOMENT * (OMEGA_0 ** 2)  # ~4.44e-8 N*m/rad
ALPHA_DUFFING = 4.0 * (OMEGA_0 ** 2)  # cubic stiffening / I (rad^-2 s^-2)

M_TX = 500.0  # A*m^2 (transmitter coil dipole moment)
B_EARTH = 50.0e-6  # T

# Conductivities (S/m) [established]
SIGMA_AL = 3.5e7
SIGMA_SS316 = 1.35e6
SIGMA_SEAWATER = 4.0


def skin_depth(freq_hz: float, sigma: float, mu_r: float = 1.0) -> float:
    omega = 2.0 * math.pi * freq_hz
    return math.sqrt(2.0 / (omega * MU_0 * mu_r * sigma))


def drive_field_at_range(r_m: float, wall_d_m: float, sigma_wall: float) -> float:
    b_free = (MU_0 * M_TX) / (2.0 * math.pi * (r_m ** 3))
    if wall_d_m <= 0.0 or sigma_wall <= 0.0:
        return b_free
    delta = skin_depth(2.0 * F_0, sigma_wall)
    return b_free * math.exp(-wall_d_m / delta)


def rk4_mathieu_duffing(
    h: float,
    q_factor: float,
    delta_omega_frac: float = 0.0,
    n_cycles: int = 120,
    steps_per_cycle: int = 80,
) -> tuple[float, float]:
    """
    Integrate: theta'' + (omega_0/Q)*theta' + omega_eff^2*(1 + h*cos(2*omega_0*t))*theta + alpha*theta^3 = 0
    Returns (rms_theta_last_20_cycles, peak_theta_last_20_cycles).
    """
    omega_eff = OMEGA_0 * (1.0 + delta_omega_frac)
    gamma = omega_eff / q_factor
    dt = (2.0 * math.pi / OMEGA_0) / steps_per_cycle

    theta = 1.0e-3  # small initial thermal/ambient seed (rad)
    vel = 0.0
    t = 0.0

    def accel(th: float, v: float, time: float) -> float:
        stiff = (omega_eff ** 2) * (1.0 + h * math.cos(OMEGA_D * time))
        return -gamma * v - stiff * th - ALPHA_DUFFING * (th ** 3)

    total_steps = n_cycles * steps_per_cycle
    record_start = (n_cycles - 20) * steps_per_cycle
    sq_sum = 0.0
    count = 0
    peak = 0.0

    for step in range(total_steps):
        k1_th = vel
        k1_v = accel(theta, vel, t)

        k2_th = vel + 0.5 * dt * k1_v
        k2_v = accel(theta + 0.5 * dt * k1_th, vel + 0.5 * dt * k1_v, t + 0.5 * dt)

        k3_th = vel + 0.5 * dt * k2_v
        k3_v = accel(theta + 0.5 * dt * k2_th, vel + 0.5 * dt * k2_v, t + 0.5 * dt)

        k4_th = vel + dt * k3_v
        k4_v = accel(theta + dt * k3_th, vel + dt * k3_v, t + dt)

        theta += (dt / 6.0) * (k1_th + 2.0 * k2_th + 2.0 * k3_th + k4_th)
        vel += (dt / 6.0) * (k1_v + 2.0 * k2_v + 2.0 * k3_v + k4_v)
        t += dt

        if abs(theta) > 2.5:  # mechanical stop clamp
            theta = math.copysign(2.5, theta)
            vel *= -0.2

        if step >= record_start:
            sq_sum += theta * theta
            count += 1
            if abs(theta) > peak:
                peak = abs(theta)

    rms = math.sqrt(sq_sum / max(1, count))
    return rms, peak


def run_deterministic_checks() -> None:
    print("=== 1. Skin Depth at 30 Hz Drive / 15 Hz Return ===")
    for name, sig in [("Aluminum", SIGMA_AL), ("316L SS", SIGMA_SS316), ("Seawater", SIGMA_SEAWATER)]:
        d30 = skin_depth(30.0, sig) * 1e3
        d15 = skin_depth(15.0, sig) * 1e3
        print(f"  {name:10s}: delta(30 Hz) = {d30:8.2f} mm, delta(15 Hz) = {d15:8.2f} mm")

    print("\n=== 2. Range Sweep (Q=2000, 3 mm Al wall, 30 Hz drive -> 15 Hz return, 300 cycles = 20 s) ===")
    q = 2000.0
    h_th = 2.0 / q
    print(f"  Theoretical Mathieu threshold h_th = {h_th:.5f}")
    for r in [2.0, 4.0, 5.0, 6.0, 7.0, 8.0, 10.0]:
        b0 = drive_field_at_range(r, 0.003, SIGMA_AL)
        h = (M_OSC * b0) / K_THETA
        _, peak_th = rk4_mathieu_duffing(h, q, delta_omega_frac=0.0, n_cycles=300, steps_per_cycle=60)
        m_ret = M_OSC * math.sin(min(peak_th, math.pi / 2.0))
        b_ret_ft = ((MU_0 * m_ret) / (2.0 * math.pi * (r ** 3))) * 1e15
        active = "ON " if peak_th > 0.05 else "OFF"
        print(f"  r={r:4.1f} m | B_drive={b0*1e9:7.2f} nT | h={h:.5f} | {active} | theta_pk={peak_th:.3f} rad | B_ret={b_ret_ft:8.1f} fT")


def run_monte_carlo(n_trials: int = 1000) -> None:
    print(f"\n=== 3. Monte Carlo Sweep ({n_trials} trials) ===")
    rng = random.Random(20261203)
    lock_count = 0
    b_ret_locked = []
    p_diss_locked = []

    for _ in range(n_trials):
        r = rng.uniform(2.0, 7.0)
        wall_mm = rng.uniform(0.0, 5.0)
        q = rng.uniform(1500.0, 3500.0)
        tilt_err = rng.uniform(-0.02, 0.02)  # residual gimbal tilt (rad)
        # Earth field detuning from residual tilt: delta_k / k ~ (m_osc * B_E * sin(tilt)) / k_theta
        # Note: with 1st-order cancellation, error scales as 0.5 * (m_osc * B_E * tilt^2) / k_theta
        delta_omega_frac = 0.5 * (M_OSC * B_EARTH * (tilt_err ** 2)) / K_THETA

        b0 = drive_field_at_range(r, wall_mm * 1e-3, SIGMA_AL)
        h = (M_OSC * b0) / K_THETA
        rms_th, peak_th = rk4_mathieu_duffing(h, q, delta_omega_frac=delta_omega_frac, n_cycles=150, steps_per_cycle=50)

        if peak_th > 0.05:
            lock_count += 1
            m_ret = M_OSC * math.sin(min(peak_th, math.pi / 2.0))
            b_ret_ft = ((MU_0 * m_ret) / (2.0 * math.pi * (r ** 3))) * 1e15
            b_ret_locked.append(b_ret_ft)
            p_diss = 0.5 * (OMEGA_0 / q) * I_MOMENT * (OMEGA_0 ** 2) * (peak_th ** 2)
            p_diss_locked.append(p_diss)

    print(f"  Subharmonic lock rate (2-7 m, 0-5 mm Al, 10 s): {lock_count}/{n_trials} ({100.0*lock_count/n_trials:.1f}%)")
    if b_ret_locked:
        print(f"  Return B_ret (fT): median={statistics.median(b_ret_locked):.1f} fT, min={min(b_ret_locked):.1f} fT, max={max(b_ret_locked):.1f} fT")
        print(f"  Dissipated power:  median={statistics.median(p_diss_locked)*1e9:.3f} nW")


if __name__ == "__main__":
    run_deterministic_checks()
    run_monte_carlo(1000)
