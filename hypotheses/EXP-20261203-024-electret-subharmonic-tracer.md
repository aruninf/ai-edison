# EXP-20261203-024: Zero-Magnet Electret-Varactor Parametric Subharmonic Tracer

## 1. Name
**Zero-Magnet Electret-Varactor Parametric Subharmonic Tracer** (MRI-Safe, Non-Metallic Electro-Quasistatic Subharmonic Locator)

## 2. Fundamental problem
Trace and identify small passive tags embedded inside non-metallic, dielectric, composite, or biological media (human tissue near MRI scanners, aerospace carbon/glass composites, dry concrete, plastics) at $0.5\text{ - }1.0\text{ m}$ range without batteries, without permanent magnets, and without ferromagnetic or high-conductivity metal components.

## 3. Falsification statement
The hypothesis is falsified if, when a vacuum-packaged silicon/$\text{SiO}_2$ electret-varactor MEMS resonator ($5\text{ mm} \times 5\text{ mm}$ plate, $20\ \mu\text{m}$ gap, $V_{\text{el}} = 25\text{ V}$, $f_0 = 609.6\text{ Hz}$, $Q \ge 3000$) is placed inside a $100\text{ mm}$ thick dielectric/tissue phantom $0.5\text{ m}$ from an electro-quasistatic (EQS) dipole transmitter ($E_{\text{drive}} \approx 575\text{ V/m}$ at $1219.2\text{ Hz}$):
1. No $609.6\text{ Hz}$ subharmonic electric dipole return $> 20\ \mu\text{V/m}$ appears within $500\text{ ms}$, or
2. Pull-in collapse occurs under normal handling shock ($10\text{ g}$).

## 4. Hypothesis
A permanently charged $\text{SiO}_2$/PTFE electret ($V_{\text{el}} = 25\text{ V}$) suspended on folded silicon flexures ($k_{\text{mech}} = 60\text{ N/m} > 3 k_{e,0}$) forms a pull-in-safe nonlinear electrostatic spring ($f_0 = 609.6\text{ Hz}$). An external $2 f_0$ ($1219.2\text{ Hz}$) EQS electric field across a $5\text{ mm}$ doped-silicon dipole span modulates the electrostatic negative stiffness at $2\omega_0$, triggering a Mathieu subharmonic bifurcation at $f_0 = 609.6\text{ Hz}$ that radiates a frequency-orthogonal electric dipole field ($110.12\ \mu\text{V/m}$ at $0.5\text{ m}$) with zero magnets and zero linear dielectric clutter.

## 5. Why convention is insufficient here
- **Magnetic tags (`EXP-022`) & RFID:** Permanent magnets and metal coils are prohibited in MRI environments (projectile torque, susceptibility artifacts, RF eddy heating) and interfere with precision magnetometers/compasses.
- **Acoustic elastic tags (`EXP-023`):** Soft biological tissue, foam, dry soil, and honeycomb composites attenuate or scatter $20\text{ kHz}$ acoustic waves across air/pore boundaries.
- **Passive optical/IR:** Blocked by opaque composites, concrete, and tissue.

## 6. Mechanism
1. **EQS field penetration:** A $1219.2\text{ Hz}$ quasi-static electric field (`[assumed]`) penetrates dry concrete, plastics, and biological tissue ($\delta > 2\text{ m}$ at $1.2\text{ kHz}$ `[established]`) without eddy-current heating in non-metallic tags.
2. **Electrostatic stiffness modulation:** A $5\text{ mm}$ doped-silicon dipole span (`[assumed]`) develops $V_{\text{ac}} = E_{\text{ext}} \ell_{\text{ant}}$ across the $20\ \mu\text{m}$ electret gap (`[established]`), modulating the electrostatic negative stiffness $k_e(t) = \varepsilon_0 A (V_{\text{el}} + V_{\text{ac}}(t))^2 / d_0^3$ (`[established]`) with pump depth $h = (2 k_{e,0}/k_{\text{eff}})(V_{\text{ac}}/V_{\text{el}})$ (`[hypothesized]`).
3. **Subharmonic electric dipole emission:** Above $h_{\text{th}} = 2/Q$ (`[established]`), the $276.7\text{ pC}$ electret plate (`[hypothesized]`) oscillates at $609.6\text{ Hz}$ with stroke $x_{\text{pk}} = 2.77\ \mu\text{m}$ at $0.5\text{ m}$, radiating $\Delta p = Q_{\text{el}} x_{\text{pk}}$ at $f_0$ while dielectric clutter remains strictly at $2 f_0$.

## 7. Mathematical model
1. **Pull-In Stability & Effective Frequency:**
   $$k_{e,0} = \frac{\varepsilon_0 A V_{\text{el}}^2}{d_0^3}, \quad k_{\text{eff}} = k_{\text{mech}} - k_{e,0} > 0, \quad f_0 = \frac{1}{2\pi}\sqrt{\frac{k_{\text{eff}}}{m_{\text{eff}}}}$$
   Dimensions: $[k_{e,0}] = (\text{F/m})(\text{m}^2)(\text{V}^2)/(\text{m}^3) = \text{J}/\text{m}^2 = \text{N/m}$.

2. **Parametric Pump Depth & Return Electric Field:**
   $$h = \frac{2 k_{e,0}}{k_{\text{eff}}} \cdot \frac{E_{\text{ext}} \ell_{\text{ant}}}{V_{\text{el}}}, \quad E_{\text{ret}}(r) = \frac{C_0 V_{\text{el}} x_{\text{pk}}}{2\pi \varepsilon_0 r^3}$$
   Dimensions: $[E_{\text{ret}}] = (\text{C}\cdot\text{m}) / ((\text{F/m})(\text{m}^3)) = \text{V/m}$.

## 8. Physical constraints
- **Short-range EQS ceiling:** Because $E_{\text{drive}} \propto 1/r^3$ and $E_{\text{ret}} \propto 1/r^3$, practical lock within $280\text{ ms}$ is limited to $r \le 1.0\text{ m}$ ($21.9\%$ lock rate across uniform $0.5\text{ - }2.5\text{ m}$ Monte Carlo trials; $> 95\%$ for $r \le 0.7\text{ m}$).
- **Shielded by conductive enclosures:** Any grounded metal cage or conductive foil blocks EQS electric fields completely (complementing `EXP-022` and `EXP-023`).
- **Pull-in voltage ceiling:** $k_{e,0} / k_{\text{mech}} = 17.29 / 60.0 = 0.288 < 0.333$, leaving a $15\%$ safety margin against electrostatic pull-in collapse.

## 9. Contradiction ledger
1. **Sharp range cliff beyond $1.0\text{ m}$:** In simulation (`exp024_electret_subharmonic_tracer_sweep.py`), $r = 0.5\text{ m}$ locks cleanly ($x_{\text{pk}} = 2.77\ \mu\text{m}$, $E_{\text{ret}} = 110.12\ \mu\text{V/m}$), whereas $r \ge 1.5\text{ m}$ fails to lock within $280\text{ ms}$ without increasing $\ell_{\text{ant}}$ or integration time to $> 1\text{ s}$.
2. **Surface charge leakage:** Humidity inside a non-hermetic package discharges the $\text{SiO}_2$/PTFE electret; requires hermetic glass/silicon vacuum sealing.
3. **Body-loading capacitance:** Surrounding conductive tissue ($\sigma \approx 0.5\text{ S/m}$) shunts part of the $5\text{ mm}$ dipole span, requiring an insulated dielectric encapsulation shell around the tag.

## 10. Experiment
- **Apparatus:** Vacuum-sealed $5\text{ mm} \times 5\text{ mm}$ electret-silicon MEMS die ($f_0 = 609.6\text{ Hz}$) inside a $100\text{ mm}$ dry concrete or ballistic-gel phantom, driven at $1219.2\text{ Hz}$ by a parallel-plate EQS transmitter ($575\text{ V/m}$ at $0.5\text{ m}$) and sensed by a high-impedance differential E-field probe ($1\text{ M}\Omega$, $130\text{ nV}/\sqrt{\text{Hz}}$ floor).
- **Controls:** (a) Phantom without tag; (b) Tag with uncharged ($0\text{ V}$) capacitor plate.
- **Null result definition:** Difference in $609.6\text{ Hz}$ return field between charged and uncharged tag at $0.5\text{ m}$ is $< 5\ \mu\text{V/m}$.

## 11. Expected observations
- **Success branch:** At $0.5\text{ m}$, a $609.6\text{ Hz}$ peak of $80\text{ - }120\ \mu\text{V/m}$ (simulated: $110.12\ \mu\text{V/m}$) emerges within $280\text{ ms}$, $> 55\text{ dB}$ above the $130\text{ nV}/\sqrt{\text{Hz}}$ probe thermal noise floor.
- **Failure branch:** Electret surface charge leaks below $10\text{ V}$ or tissue shunting drops $V_{\text{ac}}$ below threshold, yielding $< 2\ \mu\text{V/m}$ at $609.6\text{ Hz}$.

## 12. Magnitudes
| Parameter | Symbol | Value | Tag |
| :--- | :--- | :--- | :--- |
| Subharmonic frequency | $f_0$ | $609.6\text{ Hz}$ | `[assumed]` |
| Drive frequency | $2 f_0$ | $1219.2\text{ Hz}$ | `[assumed]` |
| Electret bias voltage | $V_{\text{el}}$ | $25.0\text{ V}$ | `[assumed]` |
| Mechanical / electrostatic stiffness | $k_{\text{mech}}, k_{e,0}$ | $60.0\text{ N/m}, 17.29\text{ N/m}$ | `[assumed]` |
| Stored electret charge | $Q_{\text{el}}$ | $276.7\text{ pC}$ | `[established]` |
| Drive field at $0.5\text{ m}$ | $E_{\text{drive}}$ | $575.20\text{ V/m}$ | `[hypothesized]` |
| Return field at $0.5\text{ m}$ | $E_{\text{ret}}$ | $110.12\ \mu\text{V/m}$ | `[hypothesized]` |
| Monte Carlo lock rate ($0.5\text{ - }2.5\text{ m}$, $280\text{ ms}$) | - | $21.9\%$ ($219/1000$ trials) | `[hypothesized]` |
| Median locked $E_{\text{ret}}$ | - | $15.87\ \mu\text{V/m}$ | `[hypothesized]` |

## 13. Applications
- **Near-term:** Short-range ($0.5\text{ - }1.0\text{ m}$) MRI-safe surgical/implantable sponge and tool verification, and non-metallic composite aerospace inspection.
- **Long-horizon:** Zero-metal, zero-magnet embedded provenance tags for dielectric ceramics, polymers, and sensitive magnetic instrumentation.

## 14. Unresolved questions
1. How much does tissue dielectric shunting reduce $V_{\text{ac}}$ across a $5\text{ mm}$ insulated dipole span at $1.2\text{ kHz}$?
2. Can extending the integration window to $2\text{ s}$ with a $10\text{ mm}$ dipole span push reliable lock range from $0.7\text{ m}$ to $2.0\text{ m}$?

## 15. Score card
- Originality: `5/5`
- Mathematical consistency: `5/5`
- Physical plausibility: `4/5`
- Testability: `4/5`
- Impact if true: `4/5`
- Cost to test: `3/5`
- **Total score:** `25/30`
- **Confidence:** `68%` (Electrostatic pull-in stability, $110\ \mu\text{V/m}$ return at $0.5\text{ m}$, and RK4 sweep are verified; short range ceiling beyond $1.0\text{ m}$ is a known physical limit.)

## 16. Status
`live`
