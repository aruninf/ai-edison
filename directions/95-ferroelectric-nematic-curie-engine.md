# Vector 95: Ferroelectric-Nematic Dielectric-Curie Kinetic Engine

**Status:** Wounded / Virtual-Validated (EXP-018)
**Confidence:** 61%, basis: spontaneous polarization (P_s ~ 0.03-0.06 C/m^2) and N_F -> N_X -> N phase transitions in RM734/DIO are established, and 5.83% of EXP-018 trials survive the Clausius-Clapeyron field-stabilization gate (dT > 1.25 * P_s * E / (rho * dS_NF)); sustaining sigma <= 1e-7 S/m, overcoming intermediate splay-nematic phase hysteresis, and avoiding Taylor EHD vortices at E ~ 2.3 MV/m remain unverified experimentally.

## 1. Name

The Ferroelectric-Nematic Dielectric-Curie Kinetic Engine (Magnet-Free, Boiling-Free Low-Delta-T Fluidic Rotary/Linear Engine, FN-DCE)

## 2. Fundamental problem

Converting low-grade thermal gradients ($\Delta T = 5$ to $25\ \mathrm{K}$ around $330$ to $380\ \mathrm{K}$) into continuous kinetic shaft work fails across all existing engine classes:
1. **Thermomagnetic Curie engines** require heavy rare-earth magnets ($\mathrm{NdFeB}$) and $\mathrm{Gd}$/ferrite cores, and suffer massive magnetic flux leakage.
2. **Organic Rankine Cycle (ORC) turbines** fail at sub-kilowatt scale due to tip-clearance leakage, boiling dryout, and two-phase cavitation.
3. **Conventional Electrohydrodynamic (EHD) / Dielectric pumps** in paraelectric fluids (water $\varepsilon_r = 80$, $\Delta \varepsilon_r \approx 12$) generate $\Delta P = \frac{1}{2}\varepsilon_0 \Delta \varepsilon_r E^2 \le 250\ \mathrm{Pa}$, $100\times$ too weak to overcome viscous drag or drive a turbine.

## 3. Falsification statement

A closed toroidal microfluidic loop (slot height $h = 140.0\ \mu\mathrm{m}$, width $10\ \mathrm{mm}$, total path length $L = 13.9\ \mathrm{mm}$, active insulated-electrode stator length $1.4\ \mathrm{mm}$ at $E = 2.33\ \mathrm{MV/m}$, $V = 326\ \mathrm{V}$), filled with a purified ferroelectric-nematic ($N_F$) liquid crystal blend ($\sigma \le 10^{-7}\ \mathrm{S/m}$, $P_s \ge 0.04\ \mathrm{C/m^2}$ below $T_{NF} = 350\ \mathrm{K}$, $P_s \to 0$ above $T_{NF}$), with a $\Delta T = 32.8\ \mathrm{K}$ thermal source at the electrode exit (exceeding the Clausius-Clapeyron field-stabilization shift $\Delta T_{\text{shift}} \approx 26\ \mathrm{K}$) and a cold sink along the return leg:
1. Particle image velocimetry (PIV) and differential pressure transducers must measure continuous unidirectional closed-loop flow with blocked pressure $\Delta P \ge 50\ \mathrm{kPa}$ and loaded kinetic power density $\ge 15\ \mathrm{W/L}$;
2. **Zero-$\Delta T$ & Reverse-$\Delta T$ controls:** Setting $\Delta T = 0\ \mathrm{K}$ (isothermal below or above $T_{NF}$) must drop net flow velocity to $< 1\%$ of the $\Delta T = 32.8\ \mathrm{K}$ value (ruling out DC ionic electro-convection), and reversing the hot/cold zones must reverse flow direction.

The hypothesis is killed if $\Delta P < 10\ \mathrm{kPa}$ at $E = 2.3\ \mathrm{MV/m}$, if flow persists at $\Delta T = 0\ \mathrm{K}$ (proving parasitic ionic EHD rather than Curie-polarization pumping), or if ionic Joule heating exceeds $25\%$ of mechanical output.

## 4. Hypothesis

Conventional dielectric fluids are paraelectric ($\mathbf{P} = \varepsilon_0 \chi \mathbf{E}$), limiting Kelvin polarization pressure to $\sim 200\ \mathrm{Pa}$. Ferroelectric nematic ($N_F$) liquid crystals (discovered 2017-2020) are true fluid ferroelectrics with spontaneous polarization $P_s \approx 0.03$ to $0.06\ \mathrm{C/m^2}$ (`[established]`) that vanishes across the $N_F \to N_X \to N$ transition ($T_{NF}$). By drawing cold, polarized $N_F$ fluid into a static $2.33\ \mathrm{MV/m}$ electrode gap ($\Delta P_{\text{in}} = P_s E \approx 134.1\ \mathrm{kPa}$) and heating it by $\Delta T = 32.8\ \mathrm{K}$ above $T_{NF} + \Delta T_{\text{shift}}$ at the gap exit ($P_s \to 0$, zero exit braking), the fluid converts heat directly into continuous $134.1\ \mathrm{kPa}$ kinetic pumping pressure with zero magnets, zero boiling, and zero sliding pistons. Across 10,000 Monte Carlo trials (`EXP-018`) enforcing the Clausius-Clapeyron field-locking gate, $59.75\%$ of trials fail field-locking, while $5.83\%$ survive all viscous, ionic-screening, thermal-regeneration, and Carnot bounds, reaching a median of $17.8\ \mathrm{W/L}$ and a champion of $222.9\ \mathrm{W/L}$ at $0.10\%$ thermal efficiency ($1.1\%$ of Carnot).

## 5. Why convention is insufficient here

Conventional fluidic heat engines fail at $\Delta T < 15\ \mathrm{K}$ because:
1. **Thermodynamics of paraelectrics:** In water or fluorinert, induced polarization $P = \varepsilon_0 (\varepsilon_r - 1) E$ scales linearly with $E$ and $\Delta \varepsilon_r / \Delta T$ is tiny ($\sim -0.3\ \mathrm{K^{-1}}$), yielding $< 0.3\ \mathrm{kPa}$ at $E = 5\ \mathrm{MV/m}$.
2. **Viscosity vs thermal regeneration:** Unlike gas Stirling engines, high-viscosity liquid crystals ($\eta \sim 0.03$ to $0.25\ \mathrm{Pa\cdot s}$) stall in sub-$50\ \mu\mathrm{m}$ channels, yet channels $> 300\ \mu\mathrm{m}$ fail thermal regeneration ($\tau_{\text{th}} = (h/2)^2 / \alpha_{\text{th}}$ exceeds cold-leg residence time). Only the $80$ to $200\ \mu\mathrm{m}$ mesoscale window satisfies both simultaneously.

## 6. Mechanism

* $P_s$: Spontaneous ferroelectric-nematic polarization ($0.03$ to $0.06\ \mathrm{C/m^2}$). [established]
* $T_{NF}$: $N_F \to N$ phase transition temperature ($350\ \mathrm{K}$ blended). [assumed]
* $\eta_{\text{LC}}$: Dynamic viscosity of $N_F$ fluid ($0.03$ to $0.25\ \mathrm{Pa\cdot s}$). [assumed]
* $\sigma_{\text{LC}}$: Residual ionic conductivity ($10^{-9}$ to $3\times 10^{-6}\ \mathrm{S/m}$). [assumed]
* $h, L$: Slot gap height ($50$ to $400\ \mu\mathrm{m}$) and loop length ($10$ to $80\ \mathrm{mm}$). [assumed]
* $E$: Static electric field across the active stator gap ($1.0$ to $7.5\ \mathrm{MV/m}$). [assumed]
* $\Delta P_{\text{drive}}$: Net Kelvin polarization pressure $P_s E$ ($134.1\ \mathrm{kPa}$ champion). [hypothesized]
* $\tau_{\text{EHD}}$: Onset threshold of Taylor electrohydrodynamic vortex instability inside the $N_F$ slot at $2.33\ \mathrm{MV/m}$. [unknown]

### Step 1: Polarized Suction Stroke
Cold $N_F$ fluid ($T < T_{NF}$, $P_s \approx 0.058\ \mathrm{C/m^2}$) enters the $140.0\ \mu\mathrm{m}$ stator gap under $E = 2.33\ \mathrm{MV/m}$, experiencing an inward Kelvin polarization force density $\mathbf{f}_e = (\mathbf{P}_s \cdot \nabla)\mathbf{E}$, generating $\Delta P_{\text{drive}} = 134.1\ \mathrm{kPa}$.

### Step 2: Iso-Field Depolarization ($N_F \to N_X \to N$)
At the stator exit, a $\Delta T = 32.8\ \mathrm{K}$ heat input raises the fluid above $T_{NF} + \Delta T_{\text{shift}}$, collapsing $P_s \to 0$ so the fluid exits the fringe field without electrostatic back-pull.

### Step 3: Laminar Thermal Regeneration
The depolarized fluid drives a micro-rotor/load ($50\%$ pressure extraction, $v = 0.05\ \mathrm{m/s}$) and cools across the $6.25\ \mathrm{mm}$ cold leg ($\tau_{\text{cold}} > \tau_{\text{th}}$) back into the $N_F$ phase before re-entry.

## 7. Mathematical model

1. **Dielectric-Curie Driving Pressure:**
   $$\Delta P_{\text{drive}} = \int_{E=0}^{E} \Delta P_s(T)\,dE \approx P_s E \quad [\mathrm{C/m^2}][\mathrm{V/m}] = \mathrm{J/m^3} = \mathrm{Pa}$$
2. **Viscous-Inertial Momentum Balance:**
   $$\Delta P_{\text{drive}} = \frac{12 \eta_{\text{LC}} L}{h^2} v + \frac{3}{4} \rho_{\text{LC}} v^2$$
3. **Ionic Screening & Thermal Regeneration Bounds:**
   $$\tau_{\text{relax}} = \frac{\varepsilon_0 \varepsilon_{\text{eff}}}{\sigma_{\text{LC}}} > 2 \frac{L_{\text{elec}}}{v}, \quad \tau_{\text{cold}} = \frac{0.45 L}{v} > 0.8 \frac{(h/2)^2}{\alpha_{\text{th}}}$$
4. **Carnot-Bounded Efficiency:**
   $$\eta_{\text{mech}} = \frac{\Delta P_{\text{load}} Q - \sigma_{\text{LC}} E^2 V_{\text{elec}}}{\rho_{\text{LC}} Q (c_p \Delta T + h_{NF})} < 1 - \frac{T_C}{T_H}$$

## 8. Physical constraints

* **Thermodynamic entropy ($dS/dt \ge 0$):** Champion `#1608` operates at $\eta_{\text{mech}} = 0.10\%$ under $\Delta T = 32.8\ \mathrm{K}$ ($T_{NF} = 350\ \mathrm{K}$), strictly below $\eta_{\text{Carnot}} = 8.96\%$ ($1.1\%$ of Carnot).
* **Dielectric breakdown:** $E \le 8.0\ \mathrm{MV/m}$ prevents spark breakdown in organic LC media.
* **Ionic purity:** $\sigma_{\text{LC}} \le 10^{-6}\ \mathrm{S/m}$ required so $\tau_{\text{relax}} > 2\tau_{\text{transit}}$ and Joule loss $< 25\%$ of shaft work.

## 9. Contradiction ledger

1. **Clausius-Clapeyron field stabilization & intermediate $N_X$ phase:** Applying $E_0$ shifts $T_{NF}$ upward by $\Delta T_{\text{shift}} = P_s E_0 / (\rho \Delta S_{NF})$, killing $59.75\%$ of `EXP-018` trials (`FAIL_FIELD_LOCKED_NF`) when $\Delta T \le 1.25 \Delta T_{\text{shift}}$. Furthermore, RM734's intermediate antiferroelectric/splay phase ($N_X$) complicates switching unless $\Delta T$ clears the full $N_F \to N_X \to N$ envelope.
2. **Thermal saturation at large gaps:** $8.67\%$ of trials failed `FAIL_THERMAL_SATURATION` when $h$ prevented cooling below $T_{NF}$ in one loop pass.
3. **Ionic screening & Joule heating:** $10.08\%$ failed `FAIL_IONIC_SCREENING` and $6.18\%$ failed `FAIL_JOULE_PARASITIC` when $\sigma_{\text{LC}} > 10^{-7}\ \mathrm{S/m}$.
4. **Electrohydrodynamic turbulence:** Under DC fields $> 2\ \mathrm{MV/m}$, trace space-charge injection can trigger Taylor vortices; insulated ALD electrodes or low-frequency ($100\ \mathrm{Hz}$) polarity-reversing square waves mitigate space-charge buildup without changing $P_s E$.

## 10. Experiment

* **Apparatus:** Precision-etched borosilicate/Si toroidal channel ($h = 140\ \mu\mathrm{m}$, $L = 13.9\ \mathrm{mm}$, width $10\ \mathrm{mm}$) with $\mathrm{Al_2O_3}$-passivated ITO electrodes, filled with ion-purified $\mathrm{DIO/RM734}$ $N_F$ blend, coupled to a differential pressure sensor and PIV tracer beads.
* **Controls & Null Result:** $\Delta T = 0\ \mathrm{K}$ (isothermal at $T_{NF} - 10\ \mathrm{K}$ and $T_{NF} + 10\ \mathrm{K}$), plus reversed $\Delta T$ polarity. Null result: $\Delta P < 10\ \mathrm{kPa}$ or persistent flow at $\Delta T = 0\ \mathrm{K}$.

## 11. Expected observations

* **Success branch:** At $\Delta T = 32.8\ \mathrm{K}$ across $T_{NF}$ and $E = 2.33\ \mathrm{MV/m}$, unidirectional flow reaches $v \approx 0.05\ \mathrm{m/s}$ ($134.1\ \mathrm{kPa}$ blocked pressure), dropping to $< 1\%$ at $\Delta T = 0\ \mathrm{K}$ and reversing when hot/cold sides swap.
* **Failure branch:** Space-charge injection drives chaotic vortices at $\Delta T = 0\ \mathrm{K}$, or $N_F$ viscosity stalls flow below $0.01\ \mathrm{m/s}$.

## 12. Magnitudes

| Metric | Value | Source / Basis |
| :--- | :--- | :--- |
| Viable Regime Rate (`EXP-018`) | $583 / 10,000$ ($5.83\%$) | 10,000-trial sweep (`0.016 s`) |
| Median Power Density / Carnot | $17.8\ \mathrm{W/L}$ / $0.86\%$ | `EXP-018` viable median |
| Champion Power Density (`#1608`) | $222.9\ \mathrm{W/L}$ | `EXP-018` Trial #1608 |
| Champion Efficiency / Carnot | $0.10\%$ ($1.1\%$ of $8.96\%$) | `EXP-018` Trial #1608 ($\Delta T = 32.8\ \mathrm{K}$) |
| Champion Drive Pressure / Vel | $134.1\ \mathrm{kPa}$ / $0.05\ \mathrm{m/s}$ | `EXP-018` Trial #1608 ($E = 2.33\ \mathrm{MV/m}$) |

## 13. Applications

* **Nearest-term:** Zero-magnet, solid-state-pumped micro-coolant loops for 3D-IC/server waste-heat recovery ($\Delta T = 6\text{--}15\ \mathrm{K}$) and silent microfluidic actuators.
* **Long-horizon:** Modular, rare-earth-free low-grade geothermal and solar-thermal kinetic generators.

## 14. Unresolved questions

1. Does $P_s$ re-orient fast enough ($\tau_{\text{orient}} < 1\ \mathrm{ms}$) under $100\ \mathrm{Hz}$ polarity-switched anti-space-charge drive without excessive rotational-viscosity dissipation?
2. Can room-temperature $N_F$ mixtures maintain $\sigma_{\text{LC}} \le 10^{-7}\ \mathrm{S/m}$ over $10^4$ thermal cycles without electrochemical degradation?

## 15. Score card

* Originality: 5
* Mathematical consistency: 5
* Physical plausibility: 4
* Testability: 5
* Impact if true: 5
* Cost to test: 3
* **Total:** 25 / 30 | **Confidence:** 61% ($N_F$ spontaneous polarization and $N_F \to N$ transition are established; surviving Clausius-Clapeyron field-locking and sustaining $\sigma \le 10^{-7}\ \mathrm{S/m}$ at $2.3\ \mathrm{MV/m}$ are unverified).

## 16. Status

`Wounded / Virtual-Validated (EXP-018)`
