# EXP-20261203-022: Sub-Skin-Depth Parametric Subharmonic Magneto-Elastic Tracer

## 1. Name
**Gimbal-Orthogonalized Parametric Subharmonic Magneto-Elastic Tracer** (Zero-Battery, Sub-Skin-Depth Non-Line-of-Sight Multi-Bit Locator)

## 2. Fundamental problem
Trace and uniquely identify any physical object through non-ferromagnetic conductive enclosures (aluminum, 316L stainless steel), seawater, concrete, and soil by attaching a passive, battery-free tag that resists geomagnetic detuning and overcomes transmitter subharmonic leakage.

## 3. Falsification statement
The hypothesis is falsified if, when a vacuum-encapsulated silicon/NdFeB torsion resonator ($f_0 = 15.0\text{ Hz}$, $Q \ge 1500$) is placed inside a $0.40\text{ m}$ cubic $3\text{ mm}$ aluminum enclosure at $3.0\text{ m}$ from a $500\text{ A}\cdot\text{m}^2$ transmitter driven at $30.0\text{ Hz}$ using time-gated ringdown readout:
1. The measured $15.0\text{ Hz}$ gradiometer return signal is $< 50\text{ fT}$ ($< 3\times$ the $17.6\text{ fT}$ $P_{\text{fa}} < 10^{-3}$ threshold over $20\text{ s}$), or
2. Reorienting the enclosure across 3 orthogonal axes in Earth's $50\ \mu\text{T}$ field shifts $f_0$ by more than $\pm 0.15\text{ Hz}$, breaking parametric lock.

## 4. Hypothesis
A passive mechanical torsion resonator carrying a permanent magnet, whose rotation axis is aligned parallel to Earth's local geomagnetic vector $\vec{B}_E$, experiences zero first-order geomagnetic restoring torque ($\hat{n} \cdot (\vec{m}_{\text{osc}} \times \vec{B}_E) = 0$). Driven by a $30.0\text{ Hz}$ magnetic field that penetrates a $3\text{ mm}$ aluminum box ($|T_{\text{in}}| = 0.455$), the resonator undergoes a Mathieu parametric subharmonic bifurcation ($2\omega_0 \to \omega_0 = 15.0\text{ Hz}$) above $h_{\text{th}} = 2/Q$. Because continuous-wave (CW) transmitter $15\text{ Hz}$ leakage ($-90\text{ dBc}$ with $35\text{ dB}$ reference cancellation) swamps the return signal, **time-gated ringdown readout** (switching the Tx off after pumping) is required to achieve $100\%$ detection probability at $1\text{ - }3\text{ m}$ ($3\text{ mm}$ Al) and $1\text{ m}$ ($100\text{ mm}$ Al).

## 5. Why convention is insufficient here
- **RF / EM tags (BLE, UWB, UHF RFID, GPS):** Exponentially killed by conductive walls ($\delta_{\text{Al}} = 2.7\ \mu\text{m}$ at $900\text{ MHz}$, $0.23\text{ mm}$ at $125\text{ kHz}$).
- **Acoustic / Ultrasonic tags:** $99.99\%$ reflection at solid-air boundaries.
- **Conventional EAS / Harmonic tags ($58\text{ kHz}$):** Blocked by $> 1\text{ mm}$ Al, 1-bit only, $1/r^6$ linear decay.

## 6. Mechanism
1. **3D Enclosure Diffusion (`[modeled]`):** A $0.40\text{ m} \times 0.40\text{ m} \times 0.40\text{ m}$ aluminum box solved via 3D PEEC coupled loops (`exp022_stochastic_two_way_model.py`) exhibits reciprocal transfer magnitudes:
   - $3\text{ mm}$ Al: $|T(2\text{ Hz})| = 0.992$, $|T(5\text{ Hz})| = 0.952$, $|T(15\text{ Hz})| = 0.719$, $|T(30\text{ Hz})| = 0.455$.
   - $100\text{ mm}$ Al: $|T(2\text{ Hz})| = 0.338$, $|T(5\text{ Hz})| = 0.248$, $|T(15\text{ Hz})| = 0.147$, $|T(30\text{ Hz})| = 0.102$.
2. **Langevin Stochastic Bifurcation (`[modeled]`):** Starting from thermal $k_B T$ angular noise ($\sim 6.1\times 10^{-7}\text{ rad}$), the Mathieu-Duffing oscillator locks to $15.0\text{ Hz}$ with median acquisition time $0.20\text{ s}$ ($1\text{ m}$), $3.53\text{ s}$ ($3\text{ m}$), and $16.17\text{ s}$ ($5\text{ m}$) inside $3\text{ mm}$ Al.
3. **Gradiometer & Time-Gated Readout (`[modeled]`):** A $0.5\text{ m}$ baseline OPM gradiometer ($10\text{ fT}/\sqrt{\text{Hz}}$ per sensor, $50\text{ dB}$ CMRR against $5\text{ pT}/\sqrt{\text{Hz}}$ ambient noise, $20\text{ s}$ window) has a $4.7\text{ fT}$ noise floor **only when Tx is gated off**. Under CW Tx ($-90\text{ dBc}$ leakage, $35\text{ dB}$ ref cancel), residual Tx leakage is $40,237\text{ fT}$ ($1\text{ m}$), $1,999\text{ fT}$ ($3\text{ m}$), and $443\text{ fT}$ ($5\text{ m}$), giving $P_d = 0\%$.

## 7. Mathematical model
1. **3D PEEC Eddy-Current System:** $(Z(\omega) + j\omega M)\mathbf{I} = -j\omega\mathbf{\Phi}_{\text{ext}}$, where $Z_{ii}(\omega) = R_{\text{dc},i} \frac{\gamma d}{\tanh(\gamma d)}$ and $\gamma = \sqrt{j\omega\mu_0\sigma_{\text{Al}}}$.
2. **Langevin Mathieu-Duffing Equation:**
   $$\ddot{\theta} + \frac{\omega_0}{Q}\dot{\theta} + \omega_{\text{eff}}^2 \left(1 + h\cos(2\omega_0 t)\right)\theta + \alpha\theta^3 = \sqrt{\frac{2\omega_0 k_B T}{Q I}}\,\xi(t)$$
3. **Gradiometer Signal & Noise:**
   $$\Delta B_{\text{sig}} = |B_{\text{ret}}(r) - B_{\text{ret}}(r+b)|, \quad \sigma_{\text{tot}} = \sqrt{2 e_{\text{opm}}^2 \Delta f + (B_{\text{amb}}\cdot 10^{-\text{CMRR}/20})^2 \Delta f + B_{\text{leak,res}}^2}$$

## 8. Physical constraints
- **CW Tx leakage kills detection:** Continuous $30\text{ Hz}$ pumping during readout fails ($P_d = 0\%$) at all distances unless Tx subharmonic leakage is $< -150\text{ dBc}$ or Tx is switched off (time-gated ringdown).
- **Validated modeled range:** Even with zero Tx leakage ($\sigma_{\text{tot}} = 4.7\text{ fT}$), $5.0\text{ m}$ through $3\text{ mm}$ Al produces only $14.0\text{ fT}$ gradiometer signal (below the $17.6\text{ fT}$ $P_{\text{fa}} < 10^{-3}$ threshold). **The $5\text{ m}$ detection claim is retired**; modeled range is **$1\text{ - }3\text{ m}$** ($3\text{ mm}$ Al) and **$1\text{ m}$** ($100\text{ mm}$ Al).

## 9. Contradiction ledger
1. **CW vs. Time-Gated Architecture:** Time-gated readout requires $Q \ge 1500$ so the $15\text{ Hz}$ ringdown lasts $\tau_{\text{ring}} = Q/(\pi f_0) \approx 32\text{ s}$ after Tx shutoff.
2. **Bias-magnet cross-axis torque:** A single-sided $5\text{ mT}$ bias magnet introduces radial gradients and cross-axis bending torque ($5\times 10^{-6}\text{ N}\cdot\text{m}$); requires a symmetric Helmholtz micro-pair or neutral-buoyancy outer gimbal.
3. **Seam conductivity insensitivity for coaxial excitation:** Axial ($z$) excitation induces circumferential currents parallel to a horizontal lid seam (`|T_in|` changes from `0.455` to `0.480` at `30 Hz` for `seam=0.05`); transverse excitation crossing the seam remains unmodeled.

## 10. Experiment
- **Apparatus:** $1.0\text{ m}$ Tx coil ($500\text{ A}\cdot\text{m}^2$, $30.0\text{ Hz}$ pulsed for $10\text{ s}$, then relay-isolated for $10\text{ s}$ ringdown readout), $0.40\text{ m}$ $3\text{ mm}$ aluminum box, $0.5\text{ m}$ OPM gradiometer at $r = 1.0\text{ m}$ and $3.0\text{ m}$.
- **Controls:** Empty box and epoxied-tag control during the ringdown window.
- **Null result definition:** Ringdown $15.0\text{ Hz}$ amplitude $< 20\text{ fT}$ at $3.0\text{ m}$ after Tx shutoff.

## 11. Expected observations
- **Success branch (Time-Gated):** At $r = 3.0\text{ m}$ ($3\text{ mm}$ Al), gradiometer reads $\sim 282\text{ fT}$ during ringdown ($P_d = 100\%$, $P_{\text{fa}} \le 0.5\%$, $\sigma_{\text{tot}} = 4.7\text{ fT}$).
- **Failure branch:** CW Tx leakage ($-90\text{ dBc}$) masks the tag ($P_d = 0\%$), or $Q < 500$ kills ringdown before readout.

## 12. Magnitudes (Strictly Separated: Assumed vs. Modeled; Experimental = None Yet)
| Quantity | Value (`3 mm Al`) | Value (`100 mm Al`) | Classification |
| :--- | :--- | :--- | :--- |
| Tag $f_0$ / Tx $2f_0$ | $15.0\text{ Hz}$ / $30.0\text{ Hz}$ | $15.0\text{ Hz}$ / $30.0\text{ Hz}$ | `[assumed]` |
| 3D PEEC $\|T_{\text{in}}(30\text{ Hz})\|$ | $0.455$ | $0.102$ | `[modeled]` |
| 3D PEEC $\|T_{\text{out}}(15\text{ Hz})\|$ | $0.718$ | $0.151$ | `[modeled]` |
| Gradiometer signal ($1\text{ m}$ / $3\text{ m}$ / $5\text{ m}$) | $51,260\text{ fT}$ / $281.9\text{ fT}$ / $14.0\text{ fT}$ | $6,360\text{ fT}$ / $15.9\text{ fT}$ / $0.0\text{ fT}$ | `[modeled]` |
| CW Tx noise floor ($1\text{ m}$ / $3\text{ m}$ / $5\text{ m}$) | $40,237\text{ fT}$ / $1,999\text{ fT}$ / $443\text{ fT}$ | $40,237\text{ fT}$ / $1,999\text{ fT}$ / $443\text{ fT}$ | `[modeled]` |
| Time-gated noise floor ($0\text{ Tx leak}$) | $4.7\text{ fT}$ | $4.7\text{ fT}$ | `[modeled]` |
| CW $P_d$ ($1\text{ m}$ / $3\text{ m}$ / $5\text{ m}$) | $0\%$ / $0\%$ / $0\%$ | $0\%$ / $0\%$ / $0\%$ | `[modeled]` |
| Time-gated $P_d$ ($3.0\text{ m}$, $Q=500\text{ - }2000$) | $100\%$ | $< 50\%$ (borderline) | `[modeled]` |
| Median Langevin lock time ($1\text{ m}$ / $3\text{ m}$ / $5\text{ m}$) | $0.20\text{ s}$ / $3.53\text{ s}$ / $16.17\text{ s}$ | $0.80\text{ s}$ / $15.60\text{ s}$ / none | `[modeled]` |
| Benchtop measured values | None yet | None yet | `[unmeasured]` |

## 13. Applications & Plots
- **Generated Plots:**
  - `hypotheses/simulations/plots/exp022_enclosure_transfer_function.svg`
  - `hypotheses/simulations/plots/exp022_detection_vs_distance.svg`
- **Near-term:** Time-gated zero-battery asset tracking at $1\text{ - }3\text{ m}$ inside $3\text{ mm}$ aluminum cases, or $1\text{ m}$ inside $100\text{ mm}$ aluminum blocks.

## 14. Unresolved questions
1. Transverse-axis 3D enclosure transfer function when eddy currents cross a resistive lid seam.
2. Experimental $Q$ and ringdown time $\tau_{\text{ring}}$ of a vacuum-packaged NdFeB torsion flexure under $5\text{ mT}$ Helmholtz bias.

## 15. Score card
- Originality: `4/5`
- Mathematical consistency: `5/5`
- Physical plausibility: `4/5`
- Testability: `5/5`
- Impact if true: `4/5`
- Cost to test: `3/5`
- **Total score:** `25/30`
- **Confidence:** `76%` (Complete 3D PEEC, Langevin, and gradiometer link budget models agree; CW readout is falsified in favor of time-gated ringdown at 1-3 m.)

## 16. Status
`live` (scoped to $1\text{ - }3\text{ m}$ time-gated readout; $5\text{ m}$ CW claim retired)
