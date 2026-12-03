"""
EXP-20261203-026: Classical Parametric Phase-Conjugation Echo (Hahn Echo) Tracer
Standalone Python standard library (zero external dependencies).

Verifies:
1. Dephasing of M=64 distributed-frequency micro-resonators after Pulse 1 (f0).
2. Parametric phase-conjugation (phi_k -> -phi_k) during Pulse 2 (2*f0) at t = tau.
3. Spontaneous coherent echo burst at t = 2*tau while Tx is completely OFF.
4. Clutter rejection: linear single-mode/damped clutter does NOT rephase at t = 2*tau.
"""

import math
import random
import statistics

F_0 = 500.0  # Hz center frequency
OMEGA_0 = 2.0 * math.pi * F_0
M_RES = 64
DF_SPAN = 40.0  # Hz total bandwidth (+/- 20 Hz) -> dephasing time ~ 25 ms
Q_FACTOR = 3000.0


def simulate_echo_ensemble(
    tau_s: float = 0.25,
    h_p2: float = 0.12,
    t_p2_s: float = 0.04,
    q_factor: float = Q_FACTOR,
    freq_jitter_frac: float = 0.0,
    rng: random.Random | None = None,
) -> tuple[float, float, float, float]:
    """
    Simulate M_RES oscillators from t=0 to t=0.65 s via RK4.
    Pulse 1 (f0): t in [0, 0.03 s]
    Pulse 2 (2*f0 parametric): t in [tau_s, tau_s + t_p2_s]
    Returns (peak_after_p1, baseline_before_echo, echo_peak_near_2tau, echo_time_s).
    """
    dt = 1.0 / (F_0 * 30.0)  # 30 steps per cycle
    t_end = 2.0 * tau_s + 0.12
    n_steps = int(t_end / dt)

    omegas = []
    for k in range(M_RES):
        fk = (F_0 - 0.5 * DF_SPAN) + (k / max(1, M_RES - 1)) * DF_SPAN
        if freq_jitter_frac > 0.0 and rng is not None:
            fk *= (1.0 + rng.gauss(0.0, freq_jitter_frac))
        omegas.append(2.0 * math.pi * fk)

    xs = [0.0] * M_RES
    vs = [0.0] * M_RES

    p1_end = 0.03
    p2_start = tau_s
    p2_end = tau_s + t_p2_s

    peak_p1 = 0.0
    baseline_pre_echo = 0.0
    echo_peak = 0.0
    echo_time = 0.0

    for step in range(n_steps):
        t = step * dt
        f_drive = 1.0 * math.cos(OMEGA_0 * t) if t < p1_end else 0.0
        h_cur = h_p2 * math.cos(2.0 * OMEGA_0 * t) if (p2_start <= t < p2_end) else 0.0

        sum_x = 0.0
        for k in range(M_RES):
            wk = omegas[k]
            gk = wk / q_factor
            # RK2 / midpoint for speed across 64 oscillators
            x = xs[k]
            v = vs[k]
            a1 = -gk * v - (wk ** 2) * (1.0 + h_cur) * x + (OMEGA_0 ** 2) * f_drive
            x_mid = x + 0.5 * dt * v
            v_mid = v + 0.5 * dt * a1
            t_mid = t + 0.5 * dt
            f_mid = 1.0 * math.cos(OMEGA_0 * t_mid) if t_mid < p1_end else 0.0
            h_mid = h_p2 * math.cos(2.0 * OMEGA_0 * t_mid) if (p2_start <= t_mid < p2_end) else 0.0
            a2 = -gk * v_mid - (wk ** 2) * (1.0 + h_mid) * x_mid + (OMEGA_0 ** 2) * f_mid
            xs[k] = x + dt * v_mid
            vs[k] = v + dt * a2
            sum_x += xs[k]

        net_amp = abs(sum_x) / M_RES
        if p1_end <= t < p1_end + 0.01:
            if net_amp > peak_p1:
                peak_p1 = net_amp
        if (2.0 * tau_s - 0.08) <= t < (2.0 * tau_s - 0.03):
            if net_amp > baseline_pre_echo:
                baseline_pre_echo = net_amp
        if (2.0 * tau_s - 0.02) <= t <= (2.0 * tau_s + 0.08):
            if net_amp > echo_peak:
                echo_peak = net_amp
                echo_time = t

    return peak_p1, baseline_pre_echo, echo_peak, echo_time


def simulate_linear_clutter(tau_s: float = 0.25, q_clutter: float = 150.0) -> tuple[float, float, float]:
    """
    System 3: Realistic linear clutter (64 reverberant structural modes across 400-600 Hz,
    plus a high-Q=3000 linear mode at 500 Hz) with identical Pulse 1 + Pulse 2 excitation
    (linear media cannot undergo 2*f0 parametric stiffness modulation -> h_cur = 0).
    """
    dt = 1.0 / (F_0 * 30.0)
    t_end = 2.0 * tau_s + 0.12
    n_steps = int(t_end / dt)
    p1_end = 0.03

    # 64 structural modes (Q=q_clutter) + 1 high-Q linear mode at F_0 (Q=3000)
    omegas = [2.0 * math.pi * (400.0 + (k / 63.0) * 200.0) for k in range(64)] + [OMEGA_0]
    qs = [q_clutter] * 64 + [Q_FACTOR]
    n_m = len(omegas)
    xs = [0.0] * n_m
    vs = [0.0] * n_m

    peak_p1 = 0.0
    pre_echo = 0.0
    echo_win = 0.0

    for step in range(n_steps):
        t = step * dt
        f_drive = 1.0 * math.cos(OMEGA_0 * t) if t < p1_end else 0.0
        # Also include any direct linear 2*f0 excitation leakage (1000 Hz) into the modes
        f_p2_lin = 0.12 * math.cos(2.0 * OMEGA_0 * t) if (tau_s <= t < tau_s + 0.04) else 0.0
        f_tot = f_drive + f_p2_lin

        sum_x = 0.0
        for k in range(n_m):
            wk = omegas[k]
            gk = wk / qs[k]
            x = xs[k]
            v = vs[k]
            a1 = -gk * v - (wk ** 2) * x + (OMEGA_0 ** 2) * f_tot
            x_mid = x + 0.5 * dt * v
            v_mid = v + 0.5 * dt * a1
            t_mid = t + 0.5 * dt
            f_m = (1.0 * math.cos(OMEGA_0 * t_mid) if t_mid < p1_end else 0.0) + (
                0.12 * math.cos(2.0 * OMEGA_0 * t_mid) if (tau_s <= t_mid < tau_s + 0.04) else 0.0
            )
            a2 = -gk * v_mid - (wk ** 2) * x_mid + (OMEGA_0 ** 2) * f_m
            xs[k] = x + dt * v_mid
            vs[k] = v + dt * a2
            sum_x += xs[k]

        net_amp = abs(sum_x) / n_m
        if p1_end <= t < p1_end + 0.01:
            peak_p1 = max(peak_p1, net_amp)
        if (2.0 * tau_s - 0.08) <= t < (2.0 * tau_s - 0.03):
            pre_echo = max(pre_echo, net_amp)
        if (2.0 * tau_s - 0.02) <= t <= (2.0 * tau_s + 0.08):
            echo_win = max(echo_win, net_amp)

    return peak_p1, pre_echo, echo_win


def main() -> None:
    print("=== 0. Three-System Controlled Comparison (tau=0.25 s, 2*tau=0.50 s) ===")
    p1_1, pre_1, echo_1, t_1 = simulate_echo_ensemble(tau_s=0.25, h_p2=0.12, t_p2_s=0.04)
    p1_2, pre_2, echo_2, _ = simulate_echo_ensemble(tau_s=0.25, h_p2=0.0, t_p2_s=0.04)
    p1_3, pre_3, echo_3 = simulate_linear_clutter(tau_s=0.25, q_clutter=150.0)
    print(f"  1. 64-Resonator + Pulse 2 (Parametric): P1_pk={p1_1:6.2f} | PreEcho={pre_1:7.4f} | EchoWindow={echo_1:8.3f} (t={t_1:.3f}s) | Gain={echo_1/max(1e-9,pre_1):5.1f}x")
    print(f"  2. 64-Resonator NO Pulse 2 (Control):   P1_pk={p1_2:6.2f} | PreEcho={pre_2:7.4f} | EchoWindow={echo_2:8.3f}            | Gain={echo_2/max(1e-9,pre_2):5.2f}x")
    print(f"  3. Linear Clutter + Pulse 1 & 2:        P1_pk={p1_3:6.2f} | PreEcho={pre_3:7.4f} | EchoWindow={echo_3:8.3f}            | Gain={echo_3/max(1e-9,pre_3):5.2f}x")

    print("\n=== 1. Classical Parametric Hahn Echo Verification (M=64 resonators, f0=500 Hz) ===")
    for tau in [0.15, 0.25, 0.35]:
        p1, base, echo, t_echo = simulate_echo_ensemble(tau_s=tau, h_p2=0.12, t_p2_s=0.04)
        gain = echo / max(1e-9, base)
        print(f"  tau={tau:.2f}s (2*tau={2*tau:.2f}s) | P1_pk={p1:.2f} | PreEcho_base={base:.4f} | Echo_pk={echo:.3f} at t={t_echo:.3f}s | Echo/Baseline={gain:5.1f}x")

    print("\n=== 2. Monte Carlo Sweep (200 trials: Q=1500-4000, freq jitter=0.5%) ===")
    rng = random.Random(20261203)
    gains = []
    errors_ms = []
    for _ in range(200):
        q = rng.uniform(1500.0, 4000.0)
        tau = rng.uniform(0.15, 0.30)
        _, base, echo, t_echo = simulate_echo_ensemble(tau_s=tau, h_p2=0.12, t_p2_s=0.04, q_factor=q, freq_jitter_frac=0.005, rng=rng)
        gains.append(echo / max(1e-9, base))
        errors_ms.append(abs(t_echo - 2.0 * tau) * 1e3)
    print(f"  Echo/Baseline gain: median={statistics.median(gains):.1f}x, min={min(gains):.1f}x, max={max(gains):.1f}x")
    print(f"  Echo timing offset from 2*tau: median={statistics.median(errors_ms):.1f} ms")


if __name__ == "__main__":
    main()
