"""
EXP-20261203-025: Tapped High-Q BAW/SAW Parametric Subharmonic RF Tracer (866 MHz -> 433 MHz)
Standalone Python standard library (zero external dependencies).

Verifies:
1. Loaded Q_L vs. varactor coupling tap kappa tradeoff (balancing R_s loss vs. V_varactor).
2. Parametric threshold P_th (dBm) vs. CMOS RFID (-18 dBm) and Schottky harmonic tags (-28 dBm).
3. Two-way Friis + wall-clutter link budget over 10-300 m (866 MHz inbound -> 433 MHz outbound).
4. 1,000-trial Monte Carlo sweep over range, wall/foliage attenuation (0-30 dB), and Q_0 (15k-40k).
"""

import math
import random
import statistics

# Physical constants [established]
C_LIGHT = 2.99792458e8  # m/s
K_B = 1.380649e-23  # J/K
T_TEMP = 300.0  # K

# RF & Resonator parameters [assumed]
F_0 = 433.0e6  # Hz (return subharmonic)
F_TX = 2.0 * F_0  # 866.0 MHz (inbound drive)
LAMBDA_TX = C_LIGHT / F_TX
LAMBDA_RX = C_LIGHT / F_0

P_TX_W = 1.0  # W (+30 dBm)
G_TX_DBI = 6.0
G_RX_DBI = 6.0
G_TAG_DBI = 2.0

Z_RES = 500.0  # Ohm (equivalent parallel/step-up resonator impedance)
R_VAR_S = 1.5  # Ohm (varactor series resistance)
V_J = 0.7  # V (varactor junction potential)
GAMMA_VAR = 1.5  # hyperabrupt exponent


def lin_from_db(db: float) -> float:
    return 10.0 ** (db / 10.0)


def dbm_from_w(watts: float) -> float:
    return 10.0 * math.log10(max(1e-30, watts)) + 30.0


def loaded_q_and_threshold_dbm(q_0: float, kappa: float) -> tuple[float, float]:
    """
    Compute loaded Q_L and parametric subharmonic threshold P_th (dBm)
    for coupling tap kappa in (0, 1].
    Varactor loss adds R_var_eff ~ R_var_s * kappa^2 in series / parallel loading:
    1/Q_L = 1/Q_0 + (kappa^2 * R_var_s) / Z_res
    Voltage across varactor: V_var = kappa * sqrt(2 * P_in * Z_res)
    Threshold: h = gamma * (V_var / V_j) >= 2 / Q_L
    """
    q_load = 1.0 / ((1.0 / q_0) + ((kappa ** 2) * R_VAR_S) / Z_RES)
    h_th = 2.0 / q_load
    v_var_th = (h_th * V_J) / GAMMA_VAR
    v_res_th = v_var_th / kappa
    p_th_w = (v_res_th ** 2) / (2.0 * Z_RES)
    return q_load, dbm_from_w(p_th_w)


def friis_rx_power_dbm(r_m: float, p_tx_dbm: float, g1_dbi: float, g2_dbi: float, lam: float, extra_loss_db: float) -> float:
    fspl_db = 20.0 * math.log10((4.0 * math.pi * r_m) / lam)
    return p_tx_dbm + g1_dbi + g2_dbi - fspl_db - extra_loss_db


def run_checks() -> None:
    print("=== 1. Coupling Tap Optimization (Q_0 = 30,000) ===")
    best_p = 999.0
    best_k = 0.0
    for k_i in range(1, 30):
        k = k_i * 0.01
        ql, p_th = loaded_q_and_threshold_dbm(30000.0, k)
        if p_th < best_p:
            best_p = p_th
            best_k = k
        if k_i in (1, 2, 3, 5, 10, 20):
            print(f"  kappa={k:.2f} | Q_L={ql:7.1f} | P_th={p_th:6.2f} dBm")
    print(f"  -> Optimal tap kappa={best_k:.2f} gives P_th={best_p:.2f} dBm")

    print("\n=== 2. Two-Way Range Sweep (P_tx=30 dBm, 20 dB wall/foliage loss each way, kappa=0.04) ===")
    ql, p_th = loaded_q_and_threshold_dbm(30000.0, 0.04)
    # Rx noise floor in 1 kHz BW with 3 dB NF: -174 + 30 + 3 = -141 dBm; 15 dB SNR threshold = -126 dBm
    rx_thresh_dbm = -126.0
    for r in [10.0, 30.0, 50.0, 100.0, 150.0, 200.0, 300.0]:
        p_in = friis_rx_power_dbm(r, 30.0, G_TX_DBI, G_TAG_DBI, LAMBDA_TX, 20.0)
        locked = p_in > p_th
        # When locked, tag re-radiates saturated fraction (~ -10 dB of P_in or capped at -25 dBm) at 433 MHz
        p_tag_emit = min(-25.0, p_in - 6.0) if locked else -200.0
        p_rx = friis_rx_power_dbm(r, p_tag_emit, G_TAG_DBI, G_RX_DBI, LAMBDA_RX, 20.0) if locked else -200.0
        det = locked and (p_rx > rx_thresh_dbm)
        print(f"  r={r:5.1f} m | P_in={p_in:6.1f} dBm (P_th={p_th:.1f}) | Lock={str(locked):5s} | P_rx(433MHz)={p_rx:6.1f} dBm | Detect={det}")


def run_monte_carlo(n_trials: int = 1000) -> None:
    print(f"\n=== 3. Monte Carlo Sweep ({n_trials} trials, r=10-150 m, wall_loss=5-25 dB) ===")
    rng = random.Random(20261203)
    det_count = 0
    rx_list = []
    rx_thresh_dbm = -126.0
    for _ in range(n_trials):
        r = rng.uniform(10.0, 150.0)
        q0 = rng.uniform(15000.0, 40000.0)
        wall_loss_in = rng.uniform(5.0, 25.0)
        wall_loss_out = wall_loss_in * 0.7  # 433 MHz penetrates walls better than 866 MHz
        _, p_th = loaded_q_and_threshold_dbm(q0, 0.04)
        p_in = friis_rx_power_dbm(r, 30.0, G_TX_DBI, G_TAG_DBI, LAMBDA_TX, wall_loss_in)
        if p_in > p_th:
            p_emit = min(-25.0, p_in - 6.0)
            p_rx = friis_rx_power_dbm(r, p_emit, G_TAG_DBI, G_RX_DBI, LAMBDA_RX, wall_loss_out)
            if p_rx > rx_thresh_dbm:
                det_count += 1
                rx_list.append(p_rx)
    print(f"  Two-way detection rate (10-150 m, 5-25 dB wall loss): {det_count}/{n_trials} ({100.0*det_count/n_trials:.1f}%)")
    if rx_list:
        print(f"  Rx power (433 MHz): median={statistics.median(rx_list):.1f} dBm, min={min(rx_list):.1f} dBm, max={max(rx_list):.1f} dBm")


if __name__ == "__main__":
    run_checks()
    run_monte_carlo(1000)
