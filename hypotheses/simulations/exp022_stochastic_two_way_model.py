"""
EXP-20261203-022: Complete Stochastic, Two-Way 3D Magnetic Communication Model
Standalone Python standard library (zero external dependencies).

Includes:
1. 3D PEEC eddy-current diffusion solver for a 0.40 m x 0.40 m x 0.40 m aluminum enclosure
   with explicit lid-seam conductivity and skin-effect wall impedance at 2, 5, 15, 30 Hz.
2. Exact Biot-Savart 1.0 m Tx coil -> 3D enclosure -> Tag -> 3D enclosure -> Gradiometer Rx.
3. Gradiometer receiver noise & interference budget (OPM sensor noise, correlated ambient
   noise with finite CMRR, Tx 15 Hz leakage with reference-channel cancellation).
4. Langevin stochastic dynamics for the Mathieu-Duffing tag (thermal torque noise + bias
   gradient cross-axis detuning): acquisition-time distribution, non-acquisition, phase
   switching (0 <-> pi), and false-lock probability.
5. Detection probability (Pd) & false-alarm probability (Pfa) at 1 m, 3 m, 5 m.
6. Multi-parameter sensitivity sweep & SVG plot generation.
"""

import cmath
import math
import os
import random
import statistics

# Physical constants [established]
MU_0 = 4.0 * math.pi * 1e-7  # H/m
K_B = 1.380649e-23  # J/K
T_TEMP = 300.0  # K
SIGMA_AL = 3.5e7  # S/m

# Tag baseline parameters [assumed]
M_OSC = 1.0e-3  # A*m^2 (1 mm^3 NdFeB)
I_MOMENT = 1.25e-12  # kg*m^2
Q_BASE = 2000.0
THETA_STOP = 0.45  # rad (mechanical stop)

# Tx coil parameters [assumed] (1.0 m diameter, 20 turns, 31.8 A -> M_tx = 500 A*m^2)
R_TX_COIL = 0.50  # m
N_TX_TURNS = 20
I_TX_AMP = 31.83  # A
M_TX = N_TX_TURNS * I_TX_AMP * math.pi * (R_TX_COIL ** 2)  # ~500 A*m^2


def solve_complex_linear(a_mat: list[list[complex]], b_vec: list[complex]) -> list[complex]:
    """Gaussian elimination with partial pivoting for complex NxN system."""
    n = len(b_vec)
    mat = [row[:] + [b_vec[i]] for i, row in enumerate(a_mat)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(mat[r][col]))
        mat[col], mat[piv] = mat[piv], mat[col]
        diag = mat[col][col]
        if abs(diag) < 1e-30:
            continue
        for j in range(col, n + 1):
            mat[col][j] /= diag
        for r in range(n):
            if r != col and abs(mat[r][col]) > 0.0:
                fac = mat[r][col]
                for j in range(col, n + 1):
                    mat[r][j] -= fac * mat[col][j]
    return [mat[i][n] for i in range(n)]


def square_loop_mutual_inductance(s1: float, z1: float, s2: float, z2: float, w_eff: float) -> float:
    """
    3D Neumann mutual inductance (H) between two coaxial square loops of half-sides s1, s2
    at heights z1, z2, using 12-point Gauss-midpoint integration per side.
    For self-inductance (s1==s2 and z1==z2), uses GMD offset w_eff * 0.2235.
    """
    is_self = (abs(s1 - s2) < 1e-9) and (abs(z1 - z2) < 1e-9)
    n_seg = 10
    ds1 = (2.0 * s1) / n_seg
    ds2 = (2.0 * s2) / n_seg
    gmd = 0.2235 * w_eff if is_self else 0.0
    dz = z1 - z2

    # 4 sides: +y (dir +x), +x (dir +y), -y (dir -x), -x (dir -y)
    # Only parallel sides contribute to dot product dl1 . dl2
    total = 0.0
    for i in range(n_seg):
        u1 = -s1 + (i + 0.5) * ds1
        for j in range(n_seg):
            u2 = -s2 + (j + 0.5) * ds2
            # Same-side (+y/+y and -y/-y, +x/+x and -x/-x) -> 4x parallel same-dir
            r_same = math.sqrt((u1 - u2) ** 2 + (s1 - s2) ** 2 + dz ** 2 + gmd ** 2)
            # Opposite-side (+y/-y and +x/-x) -> 4x parallel opp-dir
            r_opp = math.sqrt((u1 - u2) ** 2 + (s1 + s2) ** 2 + dz ** 2)
            total += 4.0 * ds1 * ds2 * ((1.0 / r_same) - (1.0 / r_opp))
    return (MU_0 / (4.0 * math.pi)) * total


def square_loop_bz_on_axis(s: float, z_loop: float, z_obs: float) -> float:
    """Exact Biot-Savart B_z (T/A) on z-axis at z_obs from a square loop of half-side s at z_loop."""
    dz = z_obs - z_loop
    r_diag = math.sqrt(2.0 * (s ** 2) + dz ** 2)
    denom = (s ** 2 + dz ** 2) * r_diag
    if denom < 1e-30:
        return 0.0
    return (2.0 * MU_0 * (s ** 2)) / (math.pi * denom)


def tx_coil_bz_on_axis(r_m: float) -> float:
    """Exact Biot-Savart B_z (T) on axis at distance r_m from circular Tx coil."""
    return (MU_0 * N_TX_TURNS * I_TX_AMP * (R_TX_COIL ** 2)) / (2.0 * ((R_TX_COIL ** 2 + r_m ** 2) ** 1.5))


class Enclosure3D:
    """
    3D PEEC eddy-current model for a 0.40 m x 0.40 m x 0.40 m aluminum box
    (half-side a = 0.20 m) with wall thickness d_wall and lid-seam conductivity ratio.
    """

    def __init__(self, a_half: float = 0.20, d_wall: float = 0.003, seam_cond_ratio: float = 1.0):
        self.a = a_half
        self.d = d_wall
        self.seam_ratio = seam_cond_ratio
        # Build 11 coupled 3D square loops:
        # 5 side-wall horizontal bands (z in [-a, +a]), 3 top-face rings, 3 bottom-face rings
        self.loops = []  # (half_side, z_pos, width, is_seam)
        dz_side = (2.0 * a_half) / 5.0
        for k in range(5):
            zk = -a_half + (k + 0.5) * dz_side
            is_seam = (k == 4)  # top lid seam band
            self.loops.append((a_half, zk, dz_side, is_seam))
        dr_face = a_half / 3.0
        for m in range(3):
            sm = (m + 0.5) * dr_face
            self.loops.append((sm, +a_half, dr_face, False))
            self.loops.append((sm, -a_half, dr_face, False))

        self.n = len(self.loops)
        self.m_mat = [[0.0] * self.n for _ in range(self.n)]
        for i in range(self.n):
            s1, z1, w1, _ = self.loops[i]
            for j in range(i, self.n):
                s2, z2, w2, _ = self.loops[j]
                m_ij = square_loop_mutual_inductance(s1, z1, s2, z2, 0.5 * (w1 + w2))
                self.m_mat[i][j] = m_ij
                self.m_mat[j][i] = m_ij

    def transfer_function(self, freq_hz: float, r_tx_m: float) -> tuple[complex, complex]:
        """
        Compute complex 3D transfer functions:
        T_in  = B_z_inside(0) / B_z_free(0) for Tx coil at z = -r_tx_m
        T_out = B_z_outside(r_tx_m) / B_z_dipole_free(r_tx_m) for tag at z = 0
        """
        omega = 2.0 * math.pi * freq_hz
        gamma = cmath.sqrt(1j * omega * MU_0 * SIGMA_AL)

        # Wall skin-effect impedance factor: (gamma*d) / tanh(gamma*d)
        gd = gamma * self.d
        if abs(gd) < 1e-4:
            skin_fac = complex(1.0, 0.0)
        elif gd.real > 30.0:
            skin_fac = gd
        else:
            skin_fac = gd / cmath.tanh(gd)

        z_mat = [[complex(0.0, 0.0)] * self.n for _ in range(self.n)]
        for i in range(self.n):
            s_i, _, w_i, is_seam = self.loops[i]
            perim = 8.0 * s_i
            r_dc = perim / (SIGMA_AL * w_i * self.d)
            if is_seam and self.seam_ratio < 1.0:
                # 10% of band length is seam interface
                r_dc = r_dc * (0.9 + 0.1 / max(1e-4, self.seam_ratio))
            z_mat[i][i] = r_dc * skin_fac + 1j * omega * self.m_mat[i][i]
            for j in range(self.n):
                if i != j:
                    z_mat[i][j] = 1j * omega * self.m_mat[i][j]

        # Inbound excitation: Tx coil at r_tx_m
        b_tx_center = tx_coil_bz_on_axis(r_tx_m)
        rhs_in = []
        for s_i, z_i, _, _ in self.loops:
            # Distance from Tx coil at z = -r_tx_m to loop at z_i
            b_at_loop = tx_coil_bz_on_axis(max(0.25, r_tx_m + z_i))
            phi_i = b_at_loop * (4.0 * (s_i ** 2))
            rhs_in.append(-1j * omega * phi_i)

        i_in = solve_complex_linear(z_mat, rhs_in)
        b_eddy_in = sum(i_in[k] * square_loop_bz_on_axis(self.loops[k][0], self.loops[k][1], 0.0) for k in range(self.n))
        t_in = (b_tx_center + b_eddy_in) / b_tx_center

        # Outbound excitation: unit tag dipole (m = 1 A*m^2) at center (0,0,0)
        # By reciprocity, flux through loop i from unit z-dipole at origin equals B_z(0) per unit current in loop i
        rhs_out = []
        for s_i, z_i, _, _ in self.loops:
            phi_dip = square_loop_bz_on_axis(s_i, z_i, 0.0)
            rhs_out.append(-1j * omega * phi_dip)

        i_out = solve_complex_linear(z_mat, rhs_out)
        b_dip_free = (MU_0 * 1.0) / (2.0 * math.pi * (r_tx_m ** 3))
        b_eddy_out = sum(i_out[k] * square_loop_bz_on_axis(self.loops[k][0], self.loops[k][1], r_tx_m) for k in range(self.n))
        t_out = (b_dip_free + b_eddy_out) / b_dip_free
        return t_in, t_out


def langevin_tag_trial(
    rng: random.Random,
    b_drive_amp: float,
    q_factor: float,
    f0_hz: float,
    bias_grad_detune: float,
    t_obs_s: float = 20.0,
) -> tuple[float, float, int]:
    """
    Euler-Maruyama Langevin simulation of Mathieu-Duffing tag with thermal torque noise.
    Returns (rms_theta_last_2s, lock_time_s_or_neg1, phase_flips_after_lock).
    """
    omega_0 = 2.0 * math.pi * f0_hz
    omega_eff = omega_0 * (1.0 + bias_grad_detune)
    omega_d = 2.0 * omega_0
    k_theta = I_MOMENT * (omega_0 ** 2)
    h = (M_OSC * b_drive_amp) / k_theta
    gamma = omega_eff / q_factor
    alpha_duff = 4.0 * (omega_0 ** 2)

    dt = 1.0 / (f0_hz * 40.0)  # 40 steps per cycle
    n_steps = int(t_obs_s / dt)
    # Thermal angular velocity noise std per step: sqrt(2 * gamma * k_B * T / (I * dt)) * dt
    sigma_dv = math.sqrt((2.0 * gamma * K_B * T_TEMP * dt) / I_MOMENT)

    theta = rng.gauss(0.0, math.sqrt(K_B * T_TEMP / k_theta))
    vel = rng.gauss(0.0, math.sqrt(K_B * T_TEMP / I_MOMENT))

    lock_time = -1.0
    last_sign = 0
    phase_flips = 0
    sq_sum = 0.0
    sq_cnt = 0
    rec_start = n_steps - int(2.0 / dt)

    for step in range(n_steps):
        t = step * dt
        stiff = (omega_eff ** 2) * (1.0 + h * math.cos(omega_d * t))
        acc = -gamma * vel - stiff * theta - alpha_duff * (theta ** 3)
        vel += acc * dt + rng.gauss(0.0, sigma_dv)
        theta += vel * dt

        if abs(theta) > THETA_STOP:
            theta = math.copysign(THETA_STOP, theta)
            vel = 0.0

        # Check cycle-averaged quadrature envelope & phase once per cycle
        if step % 40 == 0 and step > 0:
            env = math.hypot(theta, vel / omega_0)
            q_proj = theta * math.cos(omega_0 * t) - (vel / omega_0) * math.sin(omega_0 * t)
            if lock_time < 0.0 and env > 0.05:
                lock_time = t
                last_sign = 1 if q_proj >= 0.0 else -1
            elif lock_time >= 0.0 and env > 0.05 and abs(q_proj) > 0.02:
                cur_sign = 1 if q_proj >= 0.0 else -1
                if cur_sign != last_sign:
                    phase_flips += 1
                    last_sign = cur_sign

        if step >= rec_start:
            sq_sum += theta * theta
            sq_cnt += 1

    rms_th = math.sqrt(sq_sum / max(1, sq_cnt))
    return rms_th, lock_time, phase_flips


def gradiometer_noise_floor_ft(
    r_m: float,
    b_tx_at_r: float,
    t_obs_s: float = 20.0,
    opm_noise_ft_rtHz: float = 10.0,
    amb_noise_pt_rtHz: float = 5.0,
    cmrr_db: float = 50.0,
    tx_leak_dbc: float = -90.0,
    ref_cancel_db: float = 35.0,
) -> tuple[float, float, float, float]:
    """
    Returns (sigma_total_fT, opm_fT, amb_res_fT, tx_leak_fT) in measurement bandwidth df = 1/t_obs_s.
    """
    df = 1.0 / t_obs_s
    opm_ft = math.sqrt(2.0) * opm_noise_ft_rtHz * math.sqrt(df)
    cmrr = 10.0 ** (-cmrr_db / 20.0)
    amb_res_ft = (amb_noise_pt_rtHz * 1000.0) * cmrr * math.sqrt(df)
    tx_leak_raw_ft = (b_tx_at_r * 1e15) * (10.0 ** (tx_leak_dbc / 20.0))
    tx_leak_res_ft = tx_leak_raw_ft * (10.0 ** (-ref_cancel_db / 20.0))
    sigma_tot = math.sqrt(opm_ft ** 2 + amb_res_ft ** 2 + tx_leak_res_ft ** 2)
    return sigma_tot, opm_ft, amb_res_ft, tx_leak_res_ft


def write_svg_transfer_plot(out_path: str, freqs: list[float], mag_3mm: list[float], mag_100mm: list[float]) -> None:
    w, h = 680, 360
    pad_l, pad_r, pad_t, pad_b = 70, 30, 40, 55
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b

    def x_px(f: float) -> float:
        return pad_l + (math.log10(f) - math.log10(2.0)) / (math.log10(30.0) - math.log10(2.0)) * pw

    def y_px(db: float) -> float:
        db_clamped = max(-80.0, min(0.0, db))
        return pad_t + (0.0 - db_clamped) / 80.0 * ph

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="{w/2}" y="22" text-anchor="middle" font-family="sans-serif" font-size="14" font-weight="bold" fill="#111111">3D Enclosure Two-Way Transfer Function |T_in(2f) * T_out(f)|</text>',
    ]
    for db in [0, -20, -40, -60, -80]:
        y = y_px(db)
        lines.append(f'<line x1="{pad_l}" y1="{y:.1f}" x2="{w-pad_r}" y2="{y:.1f}" stroke="#e5e7eb" stroke-width="1"/>')
        lines.append(f'<text x="{pad_l-8}" y="{y+4:.1f}" text-anchor="end" font-family="sans-serif" font-size="11" fill="#374151">{db} dB</text>')
    for f in freqs:
        x = x_px(f)
        lines.append(f'<line x1="{x:.1f}" y1="{pad_t}" x2="{x:.1f}" y2="{h-pad_b}" stroke="#e5e7eb" stroke-width="1"/>')
        lines.append(f'<text x="{x:.1f}" y="{h-pad_b+18}" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#374151">{f:g} Hz</text>')

    pts_3 = " ".join(f"{x_px(f):.1f},{y_px(db):.1f}" for f, db in zip(freqs, mag_3mm))
    pts_100 = " ".join(f"{x_px(f):.1f},{y_px(db):.1f}" for f, db in zip(freqs, mag_100mm))
    lines.append(f'<polyline fill="none" stroke="#2563eb" stroke-width="2.5" points="{pts_3}"/>')
    lines.append(f'<polyline fill="none" stroke="#dc2626" stroke-width="2.5" points="{pts_100}"/>')
    lines.append(f'<text x="{w-pad_r-10}" y="{pad_t+18}" text-anchor="end" font-family="sans-serif" font-size="11" fill="#2563eb">3 mm Al box (seam=1.0)</text>')
    lines.append(f'<text x="{w-pad_r-10}" y="{pad_t+34}" text-anchor="end" font-family="sans-serif" font-size="11" fill="#dc2626">100 mm Al box (seam=1.0)</text>')
    lines.append('</svg>')
    with open(out_path, "w", encoding="utf-8") as fp:
        fp.write("\n".join(lines))


def write_svg_detection_plot(out_path: str, dists: list[float], pd_3mm: list[float], pd_100mm: list[float]) -> None:
    w, h = 680, 360
    pad_l, pad_r, pad_t, pad_b = 70, 30, 40, 55
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b

    def x_px(r: float) -> float:
        return pad_l + (r - 1.0) / 4.0 * pw

    def y_px(p: float) -> float:
        return pad_t + (1.0 - p) * ph

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="{w/2}" y="22" text-anchor="middle" font-family="sans-serif" font-size="14" font-weight="bold" fill="#111111">Detection Probability (Pd) vs. Distance (Pfa &lt; 1e-3, 15 Hz, 20 s)</text>',
    ]
    for p in [0.0, 0.25, 0.5, 0.75, 1.0]:
        y = y_px(p)
        lines.append(f'<line x1="{pad_l}" y1="{y:.1f}" x2="{w-pad_r}" y2="{y:.1f}" stroke="#e5e7eb" stroke-width="1"/>')
        lines.append(f'<text x="{pad_l-8}" y="{y+4:.1f}" text-anchor="end" font-family="sans-serif" font-size="11" fill="#374151">{int(p*100)}%</text>')
    for r in dists:
        x = x_px(r)
        lines.append(f'<line x1="{x:.1f}" y1="{pad_t}" x2="{x:.1f}" y2="{h-pad_b}" stroke="#e5e7eb" stroke-width="1"/>')
        lines.append(f'<text x="{x:.1f}" y="{h-pad_b+18}" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#374151">{r:g} m</text>')

    pts_3 = " ".join(f"{x_px(r):.1f},{y_px(p):.1f}" for r, p in zip(dists, pd_3mm))
    pts_100 = " ".join(f"{x_px(r):.1f},{y_px(p):.1f}" for r, p in zip(dists, pd_100mm))
    lines.append(f'<polyline fill="none" stroke="#2563eb" stroke-width="2.5" points="{pts_3}"/>')
    lines.append(f'<polyline fill="none" stroke="#dc2626" stroke-width="2.5" points="{pts_100}"/>')
    lines.append(f'<text x="{w-pad_r-10}" y="{pad_t+18}" text-anchor="end" font-family="sans-serif" font-size="11" fill="#2563eb">3 mm Al box (50 dB CMRR OPM gradiometer)</text>')
    lines.append(f'<text x="{w-pad_r-10}" y="{pad_t+34}" text-anchor="end" font-family="sans-serif" font-size="11" fill="#dc2626">100 mm Al box (50 dB CMRR OPM gradiometer)</text>')
    lines.append('</svg>')
    with open(out_path, "w", encoding="utf-8") as fp:
        fp.write("\n".join(lines))


def main() -> None:
    os.makedirs("hypotheses/simulations/plots", exist_ok=True)
    rng = random.Random(20261203)

    print("=== 1. 3D PEEC Enclosure Transfer Function (0.40 m Al Cube, r=3.0 m) ===")
    freqs = [2.0, 5.0, 15.0, 30.0]
    box_3mm = Enclosure3D(a_half=0.20, d_wall=0.003, seam_cond_ratio=1.0)
    box_100mm = Enclosure3D(a_half=0.20, d_wall=0.100, seam_cond_ratio=1.0)
    box_3mm_poor_seam = Enclosure3D(a_half=0.20, d_wall=0.003, seam_cond_ratio=0.05)

    mag_3mm_2way_db = []
    mag_100mm_2way_db = []
    for f in freqs:
        tin_3, tout_3 = box_3mm.transfer_function(f, 3.0)
        tin_100, tout_100 = box_100mm.transfer_function(f, 3.0)
        tin_ps, tout_ps = box_3mm_poor_seam.transfer_function(f, 3.0)
        # Store single-freq roundtrip |T_in(f)*T_out(f)| for plot; print individual
        db3 = 20.0 * math.log10(max(1e-6, abs(tin_3) * abs(tout_3)))
        db100 = 20.0 * math.log10(max(1e-6, abs(tin_100) * abs(tout_100)))
        mag_3mm_2way_db.append(db3)
        mag_100mm_2way_db.append(db100)
        print(f"  f={f:4.1f} Hz | 3mm Al: |T_in|={abs(tin_3):.3f} ({cmath.phase(tin_3):.2f} rad), |T_out|={abs(tout_3):.3f} | 100mm Al: |T_in|={abs(tin_100):.4f}, |T_out|={abs(tout_100):.4f} | 3mm poor seam: |T_in|={abs(tin_ps):.3f}")

    write_svg_transfer_plot("hypotheses/simulations/plots/exp022_enclosure_transfer_function.svg", freqs, mag_3mm_2way_db, mag_100mm_2way_db)

    print("\n=== 2. Two-Way Link, Gradiometer Noise & Langevin Detection (1 m, 3 m, 5 m; f0=15 Hz, 2f0=30 Hz) ===")
    dists = [1.0, 3.0, 5.0]
    pd_3mm_list = []
    pd_100mm_list = []
    n_langevin = 60  # stochastic trials per distance

    for label, box, pd_out in [("3 mm Al", box_3mm, pd_3mm_list), ("100 mm Al", box_100mm, pd_100mm_list)]:
        print(f"\n  -- Enclosure: {label} --")
        t_in_30, _ = box.transfer_function(30.0, 3.0)
        _, t_out_15 = box.transfer_function(15.0, 3.0)
        for r in dists:
            b_tx_free = tx_coil_bz_on_axis(r)
            b_drive_in = b_tx_free * abs(t_in_30)
            sigma_tot_ft, opm_ft, amb_ft, leak_ft = gradiometer_noise_floor_ft(r, b_tx_free)
            # Detection threshold for Pfa < 1e-3 (Rayleigh/Ricean amplitude threshold ~ 3.72 * sigma)
            thresh_ft = 3.72 * sigma_tot_ft

            # Run Langevin trials
            locks = 0
            detects = 0
            lock_times = []
            flips_total = 0
            sig_samples_ft = []
            for _ in range(n_langevin):
                detune = rng.gauss(0.0, 1e-4)  # small residual bias-gradient detune
                rms_th, lt, flips = langevin_tag_trial(rng, b_drive_in, Q_BASE, 15.0, detune, t_obs_s=20.0)
                if lt >= 0.0:
                    locks += 1
                    lock_times.append(lt)
                    flips_total += flips
                m_ret = M_OSC * math.sin(min(math.sqrt(2.0) * rms_th, 1.0))
                b_ret_r1 = ((MU_0 * m_ret) / (2.0 * math.pi * (r ** 3))) * abs(t_out_15) * 1e15
                b_ret_r2 = ((MU_0 * m_ret) / (2.0 * math.pi * ((r + 0.5) ** 3))) * abs(t_out_15) * 1e15
                b_grad_sig_ft = abs(b_ret_r1 - b_ret_r2)
                # Add measured complex noise realization
                obs_amp = math.hypot(b_grad_sig_ft + rng.gauss(0.0, sigma_tot_ft), rng.gauss(0.0, sigma_tot_ft))
                sig_samples_ft.append(b_grad_sig_ft)
                if obs_amp > thresh_ft:
                    detects += 1

            # False-alarm check (h = 0, no tag oscillation)
            fa_count = 0
            for _ in range(200):
                noise_amp = math.hypot(rng.gauss(0.0, sigma_tot_ft), rng.gauss(0.0, sigma_tot_ft))
                if noise_amp > thresh_ft:
                    fa_count += 1

            pd = detects / n_langevin
            pfa = fa_count / 200.0
            pd_out.append(pd)
            med_sig = statistics.median(sig_samples_ft)
            med_lt = f"{statistics.median(lock_times):.2f}s" if lock_times else "none"
            print(f"    r={r:.1f}m | B_in={b_drive_in*1e9:7.1f}nT | Sig_grad={med_sig:7.1f}fT | Noise={sigma_tot_ft:5.1f}fT (OPM:{opm_ft:.1f}, Amb:{amb_ft:.1f}, Leak:{leak_ft:.1f}) | Lock={locks}/{n_langevin} (t_med={med_lt}, flips={flips_total}) | Pd={pd*100:5.1f}% | Pfa={pfa*100:4.1f}%")

    write_svg_detection_plot("hypotheses/simulations/plots/exp022_detection_vs_distance.svg", dists, pd_3mm_list, pd_100mm_list)

    print("\n=== 3. Sensitivity Sweep at r=3.0 m (3 mm Al Box) ===")
    cases = [
        ("Baseline CW (Q=2000, CMRR=50dB, Leak=-90dBc)", 2000.0, 50.0, 1.0, 1.0e-4, -90.0),
        ("Time-Gated / Ringdown (Zero Tx Leakage)", 2000.0, 50.0, 1.0, 1.0e-4, -200.0),
        ("Time-Gated + Low Q (Q=500)", 500.0, 50.0, 1.0, 1.0e-4, -200.0),
        ("Time-Gated + Poor CMRR (35 dB)", 2000.0, 35.0, 1.0, 1.0e-4, -200.0),
        ("Time-Gated + Bias Gradient (1e-3)", 2000.0, 50.0, 1.0, 1.0e-3, -200.0),
        ("Time-Gated + Smaller Tag (m=0.3e-3)", 2000.0, 50.0, 0.3, 1.0e-4, -200.0),
    ]
    t_in_30, _ = box_3mm.transfer_function(30.0, 3.0)
    _, t_out_15 = box_3mm.transfer_function(15.0, 3.0)
    b_tx_3 = tx_coil_bz_on_axis(3.0)
    b_in_3 = b_tx_3 * abs(t_in_30)
    for name, q_v, cmrr_v, m_scale, det_v, leak_v in cases:
        sig_n, _, _, _ = gradiometer_noise_floor_ft(3.0, b_tx_3, cmrr_db=cmrr_v, tx_leak_dbc=leak_v)
        thresh = 3.72 * sig_n
        det = 0
        for _ in range(40):
            rms_th, _, _ = langevin_tag_trial(rng, b_in_3 * m_scale, q_v, 15.0, det_v, t_obs_s=20.0)
            m_ret = (M_OSC * m_scale) * math.sin(min(math.sqrt(2.0) * rms_th, 1.0))
            b1 = ((MU_0 * m_ret) / (2.0 * math.pi * 27.0)) * abs(t_out_15) * 1e15
            b2 = ((MU_0 * m_ret) / (2.0 * math.pi * (3.5 ** 3))) * abs(t_out_15) * 1e15
            obs = math.hypot(abs(b1 - b2) + rng.gauss(0.0, sig_n), rng.gauss(0.0, sig_n))
            if obs > thresh:
                det += 1
        print(f"  {name:50s} -> Pd={100.0*det/40:5.1f}% (Noise={sig_n:6.1f} fT)")


if __name__ == "__main__":
    main()
