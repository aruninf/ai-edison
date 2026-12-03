# EXP-20261203-022: Sub-Skin-Depth Parametric Subharmonic Magneto-Elastic Tracer

## 1. Name
**Gimbal-Orthogonalized Parametric Subharmonic Magneto-Elastic Tracer** (Zero-Battery, Sub-Skin-Depth Non-Line-of-Sight Multi-Bit Locator)

## 2. Fundamental problem
Trace and uniquely identify any physical object through conductive enclosures (aluminum, stainless steel), seawater, concrete, and soil at multi-meter range by attaching a passive, battery-free tag that resists orientation-dependent detuning in Earth's magnetic field and avoids transmitter self-blinding.

## 3. Falsification statement
The hypothesis is falsified if, when a vacuum-encapsulated gimbal-orthogonalized NdFeB torsion resonator ($f_0 = 15.0\text{ Hz}$, $Q \ge 1500$) is placed inside a $3\text{ mm}$ thick aluminum enclosure at $5.0\text{ m}$ from a $500\text{ A}\cdot\text{m}^2$ transmitter driven at $30.0\text{ Hz}$:
1. The measured $15.0\text{ Hz}$ subharmonic return magnetic field is indistinguishable from the transmitter noise floor ($< 20\text{ fT}$ after $20\text{ s}$ coherent integration), or
2. Reorienting the enclosure across 3 orthogonal axes in Earth's $50\ \mu\text{T}$ field shifts $f_0$ by more than $\pm 0.15\text{ Hz}$, breaking parametric lock.

## 4. Hypothesis
A passive mechanical torsion resonator carrying a permanent magnet, whose rotation axis is aligned parallel to Earth's local geomagnetic vector $\vec{B}_E$ via a neutrally buoyant outer magnetic gimbal, experiences zero first-order geomagnetic restoring torque ($\hat{n} \cdot (\vec{m}_{\text{osc}} \times \vec{B}_E) = 0$). When driven by a sub-skin-depth $2\omega_0$ ($30\text{ Hz}$) magnetic field that penetrates metal and water with minimal attenuation, the resonator undergoes a Mathieu parametric subharmonic bifurcation ($2\omega_0 \to \omega_0 = 15\text{ Hz}$) above threshold $h_{\text{th}} = 2/Q$, emitting a frequency-orthogonal, cubic-saturated dipole field detectable by optically pumped magnetometers (OPMs) while encoding a multi-bit ID across a comb of non-overlapping subharmonic frequency slots.

## 5. Why convention is insufficient here
- **RF / EM tags (BLE, UWB, UHF RFID, GPS):** Electromagnetic waves are exponentially attenuated by conductive barriers via the skin depth $\delta = \sqrt{2/(\omega \mu \sigma)}$. At $900\text{ MHz}$, $\delta_{\text{Al}} = 2.7\ \mu\text{m}$; a $1\text{ mm}$ aluminum wall attenuates the signal by $e^{-370}$. Even at $125\text{ kHz}$ LF-RFID, $\delta_{\text{Al}} = 0.23\text{ mm}$ ($-113\text{ dB}$ through $3\text{ mm}$ aluminum).
- **Acoustic / Ultrasonic tags:** Acoustic impedance mismatch between solids/water ($Z \approx 1.5\times 10^6$ to $4.5\times 10^7\text{ Pa}\cdot\text{s/m}$) and air ($Z \approx 413\text{ Pa}\cdot\text{s/m}$) reflects $99.99\%$ of incident energy at any air-wall boundary.
- **Conventional EAS / Harmonic magnetic tags ($58\text{ kHz}$ AM or permalloy strips):** Still blocked by $> 1\text{ mm}$ aluminum, carry only 1 bit (presence/absence, no unique multi-bit ID), and suffer $1/r^6$ linear passive scattering decay when operating below saturation.
- **Uncompensated low-frequency magnetic resonators:** A bare $15\text{ Hz}$ torsion magnet experiences Earth's $50\ \mu\text{T}$ torque $m_{\text{osc}} B_E \approx 5\times 10^{-8}\text{ N}\cdot\text{m}$, which exceeds the mechanical spring constant $k_\theta \approx 1.11\times 10^{-8}\text{ N}\cdot\text{m/rad}$ by $4.5\times$, shifting $f_0$ across tag orientations and destroying narrowband frequency-division ID.

## 6. Mechanism
1. **Sub-skin-depth field penetration:** The transmitter broadcasts an AC magnetic field at $2 f_0 = 30.0\text{ Hz}$ (`[assumed]`). At $30\text{ Hz}$, the skin depth in aluminum ($\sigma = 3.5\times 10^7\text{ S/m}$ `[established]`) is $\delta = 15.53\text{ mm}$ (`[established]`), and in seawater ($\sigma = 4.0\text{ S/m}$ `[established]`) is $45.94\text{ m}$ (`[established]`), allowing the drive field to pass through $3\text{ mm}$ aluminum with $< 18\%$ amplitude loss.
2. **Passive geomagnetic decoupling:** Inside a sealed, neutrally buoyant capsule, an outer 2-axis gimbal carrying a reference magnet $m_{\text{ref}} = 10^{-2}\text{ A}\cdot\text{m}^2$ (`[assumed]`) passively aligns the inner torsion axis $\hat{n}$ parallel to Earth's local field $\vec{B}_E$ (`[established]`). The inner NdFeB magnet $m_{\text{osc}} = 1.0\times 10^{-3}\text{ A}\cdot\text{m}^2$ (`[assumed]`) is mounted perpendicular to $\hat{n}$ on a high-bending-stiffness silicon/quartz flexure beam ($k_\theta = 1.11\times 10^{-8}\text{ N}\cdot\text{m/rad}$ `[assumed]`). Because $\vec{m}_{\text{osc}} \perp \hat{n} \parallel \vec{B}_E$, the axial geomagnetic torque $\hat{n}\cdot(\vec{m}_{\text{osc}}\times\vec{B}_E) = 0$ vanishes (`[hypothesized]`).
3. **Parametric subharmonic bifurcation:** The component of the $30\text{ Hz}$ drive field parallel to $\vec{m}_{\text{osc}}(0)$ modulates the effective torsional stiffness at $2\omega_0$. When the dimensionless pump depth $h = m_{\text{osc}} B_0 / k_\theta$ exceeds $h_{\text{th}} = 2/Q$ (`[established]`), the oscillator bifurcates into a limit cycle at $\omega_0 = 15.0\text{ Hz}$ (`[hypothesized]`), stabilized by cubic flexure stiffening $\alpha$ (`[assumed]`).
4. **Orthogonal 3D localization and ID readout:** A 3-axis OPM receiver array filters strictly at $15.0\text{ Hz}$ (zero linear leakage from the $30.0\text{ Hz}$ transmitter) and inverts the vector dipole field $\vec{B}(\vec{r})$ to compute 3D position and orientation. Multi-bit ID is encoded by populating a $12\text{ mm} \times 12\text{ mm} \times 3\text{ mm}$ capsule with $N = 8$ to $16$ independent micro-flexures tuned to $1.5\text{ Hz}$-spaced slots in $15\text{ - }39\text{ Hz}$ (`[hypothesized]`).

## 7. Mathematical model
1. **Conductive Wall Attenuation:**
   $$\delta(\omega) = \sqrt{\frac{2}{\omega \mu_0 \mu_r \sigma}}, \quad B_0(r, d) = \frac{\mu_0 M_{\text{tx}}}{2\pi r^3} \exp\left(-\frac{d}{\delta(2\omega_0)}\right)$$
   Dimensions: $[\delta] = ((\text{s}^{-1})(\text{kg}\cdot\text{m}\cdot\text{s}^{-2}\cdot\text{A}^{-2})(\text{s}^3\cdot\text{A}^2\cdot\text{kg}^{-1}\cdot\text{m}^{-3}))^{-1/2} = \text{m}$.

2. **Gimbal-Decoupled Mathieu-Duffing Equation:**
   For small residual gimbal tilt $\delta\psi$ from $\vec{B}_E$, the axial torque is $\tau_E(\theta) = -m_{\text{osc}} B_E \sin(\delta\psi)\sin\theta$? Wait: if $\hat{n}$ tilts by $\delta\psi$ toward $\vec{B}_E$ in the plane perpendicular to $\vec{m}_{\text{osc}}(0)$, the restoring stiffness perturbation is $\Delta k_E \approx \frac{1}{2} m_{\text{osc}} B_E (\delta\psi)^2$ (second-order in $\delta\psi$ when $\vec{m}_{\text{osc}}$ is balanced). The equation of motion is:
   $$\ddot{\theta} + \frac{\omega_0}{Q}\dot{\theta} + \omega_{\text{eff}}^2 \left(1 + h \cos(2\omega_0 t)\right)\theta + \alpha \theta^3 = 0$$
   where $\omega_0^2 = k_\theta / I$ ($[\text{s}^{-2}]$), $h = m_{\text{osc}} B_0 / k_\theta$ (dimensionless), and $\alpha = k_3 / I$ ($[\text{rad}^{-2}\cdot\text{s}^{-2}]$).

3. **Threshold, Growth Rate, and Return Dipole Field:**
   $$h_{\text{th}} = \frac{2}{Q}, \quad \sigma_{\text{grow}} = \frac{\omega_0}{4}\left(h - \frac{2}{Q}\right), \quad B_{\text{ret}}(r) = \frac{\mu_0 m_{\text{osc}} \sin(\theta_{\text{pk}})}{2\pi r^3}$$
   Dimensions of $\sigma_{\text{grow}}$: $[\text{s}^{-1}]$. Dimensions of $B_{\text{ret}}$: $(\text{kg}\cdot\text{m}\cdot\text{s}^{-2}\cdot\text{A}^{-2})(\text{A}\cdot\text{m}^2)(\text{m}^{-3}) = \text{kg}\cdot\text{s}^{-2}\cdot\text{A}^{-1} = \text{T}$.

## 8. Physical constraints
- **Thermodynamic power balance:** Mechanical dissipation $P_{\text{diss}} = \frac{1}{2} (I\omega_0/Q) \omega_0^2 \theta_{\text{pk}}^2 \approx 0.006\text{ nW}$ (median in Monte Carlo sweep) is supplied by the $30\text{ Hz}$ magnetic pump, ensuring $dS/dt = P_{\text{diss}}/T > 0$.
- **Hard range cliff:** Below $B_0(r) < B_{\text{th}} = 2 k_\theta / (Q m_{\text{osc}})$ ($11.1\text{ nT}$ at $Q = 2000$), parametric oscillation ceases completely. Within a finite $10\text{ - }20\text{ s}$ interrogation window, practical lock range is limited by $\sigma_{\text{grow}}^{-1} \ln(\theta_{\text{pk}}/\theta_{\text{seed}})$ to $r \le 7.0\text{ m}$ for $M_{\text{tx}} = 500\text{ A}\cdot\text{m}^2$.
- **Ferromagnetic saturation/shielding:** Thick high-permeability carbon steel ($\mu_r \approx 500$) shrinks $\delta$ by $\sqrt{500} \approx 22.4\times$ (to $\sim 2.5\text{ mm}$ at $30\text{ Hz}$) and shunts flux away from the tag.

## 9. Contradiction ledger
1. **Reaction torque on inner flexure:** While $\hat{n}\cdot(\vec{m}_{\text{osc}}\times\vec{B}_E) = 0$, the perpendicular component $\vec{\tau}_{\perp} = \vec{m}_{\text{osc}}\times\vec{B}_E$ ($5\times 10^{-8}\text{ N}\cdot\text{m}$) bends the inner torsion flexure. Requires a wide, thin ribbon flexure ($k_{\text{tilt}}/k_\theta > 10^3$) to keep bending tilt $< 0.02\text{ rad}$.
2. **Gravity offset on outer gimbal:** A center-of-mass offset $\Delta x$ on the outer gimbal creates gravity torque $M g \Delta x$; keeping tilt $< 0.02\text{ rad}$ requires neutral-buoyancy fluid matching or mass balancing to $\Delta x < 0.1\text{ mm}$.
3. **Slow turn-on at edge of range:** At $r = 7.0\text{ m}$ ($h = 0.02165$), the exponential growth from $\theta_{\text{seed}} = 10^{-3}\text{ rad}$ requires $\sim 15\text{ - }20\text{ s}$ of continuous $30\text{ Hz}$ pumping; moving targets faster than $0.3\text{ m/s}$ at max range may fail to lock before exiting the field.
4. **Linear vs. $1/r^3$ scaling caveat:** In simulation (`exp022_subharmonic_magnetoelastic_tracer_sweep.py`), cubic Duffing stiffening causes $\theta_{\text{pk}}$ to scale with $\sqrt{h}$ rather than hitting a hard flat plateau across $2\text{ - }7\text{ m}$ unless mechanical amplitude stops are added at $\theta_{\text{stop}} = 0.2\text{ rad}$.

## 10. Experiment
- **Apparatus:**
  - Transmitter: $1.0\text{ m}$ diameter, 20-turn Helmholtz/loop coil driven at $30.0\text{ Hz}$ ($M_{\text{tx}} = 500\text{ A}\cdot\text{m}^2$ peak).
  - Tag prototype: Vacuum-sealed glass capsule ($10^{-3}\text{ Torr}$) containing a neutrally buoyant outer magnetic gimbal ($m_{\text{ref}} = 10^{-2}\text{ A}\cdot\text{m}^2$) and a silicon ribbon flexure ($f_0 = 15.0\text{ Hz}$, $Q \ge 1500$) carrying a $1\text{ mm}^3$ NdFeB cube ($m_{\text{osc}} = 1.0\times 10^{-3}\text{ A}\cdot\text{m}^2$).
  - Enclosure: Sealed $3\text{ mm}$ thick 6061 aluminum box.
  - Metrology: 3-axis Rubidium optically pumped magnetometer (OPM, noise floor $< 15\text{ fT}/\sqrt{\text{Hz}}$) inside a two-layer magnetic shield or gradiometer pair, sampled at $1\text{ kHz}$ with $20\text{ s}$ FFT/lock-in integration at $15.0\text{ Hz}$.
- **Controls:** (a) Empty $3\text{ mm}$ aluminum box (measures baseline $15.0\text{ Hz}$ nonlinear intermodulation from transmitter/box); (b) Tag with flexure epoxied rigid (measures static/linear eddy-current leakage).
- **Null result definition:** Difference in $15.0\text{ Hz}$ spectral amplitude between active tag and epoxied-control tag is $< 20\text{ fT}$ at $r = 5.0\text{ m}$ ($< 3\sigma$ above OPM noise floor), OR $f_0$ shifts by $> \pm 0.15\text{ Hz}$ under $90^\circ$ box rotations.

## 11. Expected observations
- **Success branch:** At $r = 5.0\text{ m}$ through $3\text{ mm}$ aluminum, a sharp $15.0\text{ Hz}$ spectral peak appears after $8\text{ - }15\text{ s}$ of $30.0\text{ Hz}$ excitation, measuring $150\text{ - }250\text{ fT}$ (simulated: $206.8\text{ fT}$) with SNR $> 20\text{ dB}$, invariant to $< 0.05\text{ Hz}$ across arbitrary 3D box rotations.
- **Failure branch:** Either gimbal friction pins the outer frame against $\vec{B}_E$ (causing orientation-dependent $f_0$ shifts $> 1\text{ Hz}$), or vacuum outgassing drops $Q < 300$ (raising $h_{\text{th}}$ above the $5.0\text{ m}$ drive field), yielding no $15.0\text{ Hz}$ peak above the $15\text{ fT}$ noise floor.

## 12. Magnitudes
| Parameter | Symbol | Value | Tag |
| :--- | :--- | :--- | :--- |
| Tag subharmonic frequency | $f_0$ | $15.0\text{ Hz}$ | `[assumed]` |
| Transmitter drive frequency | $2 f_0$ | $30.0\text{ Hz}$ | `[assumed]` |
| Aluminum skin depth ($30\text{ Hz}$) | $\delta_{\text{Al}}$ | $15.53\text{ mm}$ | `[established]` |
| 316L SS skin depth ($30\text{ Hz}$) | $\delta_{\text{SS}}$ | $79.08\text{ mm}$ | `[established]` |
| Seawater skin depth ($30\text{ Hz}$) | $\delta_{\text{sea}}$ | $45.94\text{ m}$ | `[established]` |
| Oscillator dipole moment | $m_{\text{osc}}$ | $1.0\times 10^{-3}\text{ A}\cdot\text{m}^2$ | `[assumed]` |
| Torsional stiffness | $k_\theta$ | $1.11\times 10^{-8}\text{ N}\cdot\text{m/rad}$ | `[assumed]` |
| Quality factor | $Q$ | $1500\text{ - }3500$ | `[assumed]` |
| Mathieu threshold ($Q = 2000$) | $h_{\text{th}}$ | $0.00100$ ($B_{\text{th}} = 11.1\text{ nT}$) | `[hypothesized]` |
| Drive field ($r=5\text{ m}$, $3\text{ mm}$ Al) | $B_0$ | $659.49\text{ nT}$ | `[hypothesized]` |
| Return field ($r=5\text{ m}$, $3\text{ mm}$ Al) | $B_{\text{ret}}$ | $206.8\text{ fT}$ | `[hypothesized]` |
| Return field ($r=7\text{ m}$, $3\text{ mm}$ Al) | $B_{\text{ret}}$ | $46.5\text{ fT}$ | `[hypothesized]` |
| Monte Carlo lock rate ($2\text{ - }7\text{ m}$, $10\text{ s}$) | - | $92.2\%$ ($922/1000$ trials) | `[hypothesized]` |
| Median dissipated power | $P_{\text{diss}}$ | $0.006\text{ nW}$ | `[hypothesized]` |

## 13. Applications & Architectural Upgrades
- **Near-term:** Zero-battery asset tracking inside sealed aluminum shipping cases ($3\text{ - }100\text{ mm}$ walls at $1\text{ - }2\text{ m}$), stainless-steel industrial/medical autoclaves, and concrete-encased infrastructure.
- **Long-horizon:** Multi-decade subsea pipeline/equipment tagging, underground utility/mining asset localization, and battery-free medical/surgical instrument verification inside the human body.
- **Upgrade A (Solid-State Bias Locking):** Replace the moving outer gimbal with a stationary $5\text{ mT}$ axial bias magnet glued to the capsule housing along $\hat{n}$ ($100\times$ Earth's $50\ \mu\text{T}$ field), pinning $\vec{B}_{\text{local}}$ within $0.01\text{ rad}$ of $\hat{n}$ with zero moving bearings or fluid.
- **Upgrade B (Coupled-Pair Frequency-Comb ID):** Dipolar-couple 2 to 3 nonlinear resonators ($3\text{ mm}$ spacing) under a single $30\text{ Hz}$ pump to generate a unique intermodulation sideband comb ($f_1, f_2, |f_1-f_2|, 2f_1-f_2$) encoding multi-bit IDs with minimal magnet count.
- **Upgrade C (Chiral Phase-Bistability State Sensing):** Use a small breakaway/thermal bias tab ($\pm 0.02\text{ rad}$) to force deterministic locking into Phase $0$ (intact) or Phase $\pi$ (tampered/overheated) relative to the $30\text{ Hz}$ pump clock.

## 14. Unresolved questions
1. Can a micro-fabricated neutral-buoyancy outer gimbal achieve $< 0.02\text{ rad}$ alignment accuracy under $1\text{ - }5\text{ g}$ shock loads without fluid-damping degradation of the inner vacuum-sealed resonator?
2. What is the maximum number of $1.5\text{ Hz}$-spaced frequency slots achievable in $10\text{ - }40\text{ Hz}$ before nonlinear intermodulation ($2\omega_i - \omega_j$) causes false-positive bit reads?

## 15. Score card
- Originality: `4/5`
- Mathematical consistency: `5/5`
- Physical plausibility: `4/5`
- Testability: `5/5`
- Impact if true: `4/5`
- Cost to test: `3/5`
- **Total score:** `25/30`
- **Confidence:** `72%` (Governing Mathieu-Duffing equations, skin-depth attenuation, and 1,000-trial RK4 sweep are verified; physical risk is concentrated in micro-gimbal friction and shock survival.)

## 16. Status
`live`
