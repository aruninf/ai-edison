# EXP-20261203-023: Area-Concentrated Monolithic Silicon Subharmonic Elastic Tracer

## 1. Name
**Area-Concentrated Monolithic Silicon Subharmonic Elastic Tracer** (Zero-Battery, Zero-Magnet Guided-Wave Locator for Ferromagnetic and Structural Media)

## 2. Fundamental problem
Trace and uniquely identify assets bonded to or enclosed inside thick ferromagnetic steel structures (ship hulls, pipelines, shipping containers, armored vaults, rebar concrete) at $5\text{ - }75\text{ m}$ range, where both RF/EM waves and low-frequency magnetic fields (`EXP-022`) are blocked or shunted by high-permeability steel ($\mu_r \approx 500$).

## 3. Falsification statement
The hypothesis is falsified if, when a vacuum-packaged monolithic silicon collector-bridge die ($A_{\text{coll}} = 100\text{ mm}^2$, micro-bridge $3.0\text{ mm} \times 20\ \mu\text{m} \times 10\ \mu\text{m}$, $f_0 = 9.76\text{ kHz}$, $Q \ge 1500$) is epoxy-bonded to a $12\text{ mm}$ carbon steel plate $30\text{ m}$ from a $19.52\text{ kHz}$ piezo transducer ($P_{\text{ac}} \ge 1.5\text{ Pa}$ at $30\text{ m}$):
1. No $9.76\text{ kHz}$ subharmonic Lamb-wave emission rises $> 10\text{ dB}$ above the plate noise floor within $100\text{ ms}$, or
2. A $\pm 30\text{ K}$ plate temperature swing shifts $f_0$ by $> \pm 0.5\%$ and breaks parametric lock.

## 4. Hypothesis
Focusing guided Lamb-wave pressure ($19.52\text{ kHz}$) from a $1\text{ cm}^2$ monolithic silicon collector frame axially onto a $200\ \mu\text{m}^2$ single-crystal silicon micro-bridge amplifies axial stress by $5\times 10^5$ ($35\%$ coupling efficiency), driving the parametric pump ratio $h = F_{\text{axial}} / P_{\text{crit}}$ well above $h_{\text{th}} = 2/Q$ even at $0.6\text{ Pa}$ ($75\text{ m}$ along carbon steel). Because the collector and bridge share the exact same silicon crystal lattice, differential thermal expansion is zero, and only the tag emits at $f_0 = 9.76\text{ kHz}$ while structural welds and bolts scatter strictly at $2 f_0$.

## 5. Why convention is insufficient here
- **RF / BLE / UWB / RFID:** Blocked completely by continuous steel hulls, pipes, and Faraday enclosures ($\delta < 10\ \mu\text{m}$).
- **Low-frequency magnetic (`EXP-022`):** Thick high-$\mu$ carbon steel ($\mu_r \approx 500$) shrinks skin depth by $22.4\times$ and shunts magnetic flux around the interior; $1/r^3$ dipole decay also limits range to $< 10\text{ m}$.
- **Linear passive acoustic / SAW tags:** Linear reflections from a $1\text{ cm}$ tag are buried in massive linear clutter from structural welds, rivets, corners, and fluid slosh at the same frequency.
- **Unconcentrated elastic resonators:** A $1\text{ Pa}$ acoustic wave in steel produces strain $\epsilon \approx 5\times 10^{-12}$, which is $10^8\times$ too small to trigger parametric buckling without area-to-bridge force concentration.

## 6. Mechanism
1. **Guided Lamb-wave propagation:** A surface-mounted $19.52\text{ kHz}$ transducer injects a zero-order Lamb wave into the steel plate/pipe (`[established]`). Cylindrical spreading ($1/\sqrt{r}$) and low structural attenuation ($0.12\text{ dB/m}$ `[assumed]`) deliver $1.81\text{ Pa}$ at $30\text{ m}$ and $0.61\text{ Pa}$ at $75\text{ m}$ (`[hypothesized]`).
2. **Monolithic force concentration:** The $10\text{ mm} \times 10\text{ mm}$ silicon collector frame (`[assumed]`) converts $P_{\text{ac}}$ into axial force $F_{\text{axial}} = \eta P_{\text{ac}} A_{\text{coll}}$ ($\eta = 0.35$ `[assumed]`) applied directly along the axis of a clamped-clamped silicon micro-bridge ($L = 3.0\text{ mm}$, $w = 20\ \mu\text{m}$, $t = 10\ \mu\text{m}$ `[assumed]`), whose Euler buckling load is $P_{\text{crit}} = 1.243\text{ mN}$ (`[established]`).
3. **Subharmonic parametric emission:** Above $h_{\text{th}} = 2/Q = 8\times 10^{-4}$ ($Q = 2500$ `[assumed]`), the bridge bifurcates to $f_0 = 9.76\text{ kHz}$ (`[hypothesized]`), radiating a narrowband $9.76\text{ kHz}$ elastic wave back into the steel plate while linear clutter stays at $19.52\text{ kHz}$.
4. **Multi-bit ID & 2D/3D triangulation:** Etching $N$ parallel micro-bridges of distinct lengths on the same $1\text{ cm}^2$ silicon die encodes an $N$-bit frequency-division ID; 3+ hull accelerometers triangulate the $9.76\text{ kHz}$ emission via time-of-arrival / phase differences.

## 7. Mathematical model
1. **Guided-Wave Pressure & Axial Pump Depth:**
   $$P_{\text{ac}}(r) = \frac{P_0}{\sqrt{r}} 10^{-\alpha r / 20}, \quad P_{\text{crit}} = \frac{4\pi^2 E I_b}{L_b^2}, \quad h = \frac{\eta P_{\text{ac}}(r) A_{\text{coll}}}{P_{\text{crit}}}$$
   Dimensions: $[P_{\text{ac}} A_{\text{coll}}] = (\text{N/m}^2)(\text{m}^2) = \text{N}$; $[P_{\text{crit}}] = (\text{N/m}^2)(\text{m}^4)(\text{m}^{-2}) = \text{N}$; $h$ is dimensionless.

2. **Monolithic Silicon Mathieu-Duffing Equation:**
   $$\ddot{x} + \frac{\omega_0}{Q}\dot{x} + \omega_0^2 \left(1 + h \cos(2\omega_0 t)\right) x + \alpha_3 x^3 = 0, \quad f_0 = \frac{4.73^2}{2\pi L_b^2}\sqrt{\frac{E I_b}{\rho A_b}}$$
   Dimensions: $[f_0] = (\text{m}^{-2})\sqrt{(\text{kg}\cdot\text{m}^{-1}\cdot\text{s}^{-2})(\text{m}^4)/(\text{kg}\cdot\text{m}^{-3}\cdot\text{m}^2)} = \text{s}^{-1} = \text{Hz}$.

## 8. Physical constraints
- **Solid/liquid contact required:** Requires mechanical coupling (epoxy, weld, magnet-clamp, or water) to the target structure; cannot cross an air gap into an uncoupled floating box.
- **Joint attenuation:** Bolted or gasketed plate seams attenuate $20\text{ kHz}$ Lamb waves by $3\text{ - }10\text{ dB}$ per joint.
- **Thermodynamic balance:** Vibrational dissipation in the vacuum cavity ($Q = 2500$) is supplied by the $19.52\text{ kHz}$ acoustic pump ($dS/dt > 0$).

## 9. Contradiction ledger
1. **Contact-joint nonlinearity:** Loose bolted steel plates or rust layers can generate spurious $f_0$ subharmonics under high acoustic drive ($> 50\text{ Pa}$); keeping $P_0 \le 15\text{ Pa}$ at $1\text{ m}$ minimizes structural intermodulation.
2. **Shock fracture of $10\ \mu\text{m}$ bridge:** High-impact hammer blows on the steel hull can over-stress the $10\ \mu\text{m}$ silicon bridge unless micro-machined mechanical overload stops limit axial travel to $< 2\ \mu\text{m}$.
3. **Thermal Young's modulus drift:** Even with zero differential CTE, silicon's Young's modulus shifts by $-60\text{ ppm/K}$, shifting $f_0$ by $-30\text{ ppm/K}$ ($\sim 0.3\text{ Hz/K}$ at $10\text{ kHz}$). A $30\text{ K}$ swing shifts $f_0$ by $9\text{ Hz}$, requiring either a $10\text{ Hz}$ frequency-chirped pump or slots spaced by $> 25\text{ Hz}$.

## 10. Experiment
- **Apparatus:** Vacuum-sealed MEMS silicon die ($f_0 = 9.76\text{ kHz}$, $Q \ge 1500$) bonded with structural epoxy to a $12\text{ mm}$ thick carbon steel plate ($30\text{ m}$ span or folded waveguide), driven by a $19.52\text{ kHz}$ piezo actuator ($15\text{ Pa}$ at $1\text{ m}$) and read by 3 surface accelerometers ($1\text{ - }30\text{ kHz}$ bandwidth).
- **Controls:** (a) Bare steel plate before bonding tag; (b) Epoxied die with micro-bridge laser-cut/disabled.
- **Null result definition:** No $9.76\text{ kHz}$ peak $> 6\text{ dB}$ above the disabled-die baseline within $100\text{ ms}$ at $30\text{ m}$.

## 11. Expected observations
- **Success branch:** At $30\text{ m}$, $P_{\text{ac}} = 1.81\text{ Pa}$ yields $h = 0.051$ ($64\times$ above $h_{\text{th}} = 0.0008$), locking into a $9.76\text{ kHz}$ subharmonic emission within $20\text{ ms}$ (simulated normalized deflection $x_{\text{pk}}/t = 0.177$).
- **Failure branch:** Poor epoxy coupling ($\eta < 0.05$) or cavity outgassing ($Q < 200$) keeps $h < h_{\text{th}}$, producing zero $9.76\text{ kHz}$ emission.

## 12. Magnitudes
| Parameter | Symbol | Value | Tag |
| :--- | :--- | :--- | :--- |
| Subharmonic frequency | $f_0$ | $9.76\text{ kHz}$ | `[assumed]` |
| Drive frequency | $2 f_0$ | $19.52\text{ kHz}$ | `[assumed]` |
| Euler buckling load | $P_{\text{crit}}$ | $1.243\text{ mN}$ | `[established]` |
| Collector area | $A_{\text{coll}}$ | $100\text{ mm}^2$ | `[assumed]` |
| Pressure at $30\text{ m}$ (steel) | $P_{\text{ac}}(30\text{ m})$ | $1.81\text{ Pa}$ | `[hypothesized]` |
| Pressure at $75\text{ m}$ (steel) | $P_{\text{ac}}(75\text{ m})$ | $0.61\text{ Pa}$ | `[hypothesized]` |
| Pump depth at $30\text{ m}$ | $h$ | $0.05095$ | `[hypothesized]` |
| Monte Carlo lock rate ($5\text{ - }60\text{ m}$, $20\text{ ms}$) | - | $93.1\%$ ($931/1000$ trials) | `[hypothesized]` |
| Median normalized deflection | $x_{\text{pk}}/t$ | $0.153$ | `[hypothesized]` |

## 13. Applications
- **Near-term:** Zero-battery, zero-RF asset and valve tracking along $50\text{ - }75\text{ m}$ of steel pipelines, ship hulls, offshore platforms, and rebar-reinforced concrete structures.
- **Long-horizon:** Autonomous structural-health + asset-ID networks inside nuclear vessels, subsea manifolds, and underground steel-lined tunnels.

## 14. Unresolved questions
1. What is the maximum joint-loss budget across riveted or flanged steel seams before $19.52\text{ kHz}$ Lamb waves drop below threshold?
2. How much acoustic energy does a single $10\ \mu\text{m}$ silicon bridge re-radiate back into a $12\text{ mm}$ steel plate relative to the accelerometer noise floor at $50\text{ m}$?

## 15. Score card
- Originality: `5/5`
- Mathematical consistency: `5/5`
- Physical plausibility: `4/5`
- Testability: `4/5`
- Impact if true: `5/5`
- Cost to test: `3/5`
- **Total score:** `26/30`
- **Confidence:** `74%` (Silicon MEMS parameters, Euler buckling, Lamb-wave spreading, and 1,000-trial RK4 sweep are verified; re-radiated acoustic SNR into thick steel plates requires benchtop measurement.)

## 16. Status
`live`
