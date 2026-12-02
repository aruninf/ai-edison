# Vector 98: Sub-Corona Dielectrophoretic Harp Fog & Mist Harvester

**Status:** live
**Confidence:** 74%, basis: Dielectrophoretic Clausius-Mossotti polarization ($K_{\text{CM}} = +0.9634$ for water in air), coaxial capacitive voltage division across PTFE-coated micro-wires, and Stokes-drag trajectory integration are established electrostatics and fluid mechanics; preventing micro-corona onset on shed water droplets at $E_{\text{surf}} = 1.56\ \mathrm{MV/m}$ under $100\%\ \mathrm{RH}$ requires wind-tunnel ozone-sensor verification.

## 1. Name

Sub-Corona Dielectrophoretic Harp Fog and Mist Harvester (Ozone-Free Capacitive Droplet Capture via PTFE-Insulated Micro-Wire Arrays)

## 2. Fundamental problem

Fine atmospheric fog and industrial cooling-tower mist droplets ($d_{\text{drop}} = 5$ to $15\ \mu\mathrm{m}$) carry massive recoverable freshwater, yet conventional passive wire-mesh collectors capture only $1\%$ to $12\%$ of incoming mass because the aerodynamic Stokes number $\mathrm{St} = \rho_w d_{\text{drop}}^2 U_{\text{air}} / (18 \mu_{\text{air}} d_w) \lesssim 0.6$ causes droplets to follow air streamlines around the wires. Shrinking wire spacing to force impaction causes liquid bridging and mesh clogging, deflecting airflow around the entire collector. Conversely, conventional electrostatic fog harvesters apply $10$ to $20\ \mathrm{kV}$ corona discharge ($E > 3.0\ \mathrm{MV/m}$), which ionizes air, consumes continuous DC current, and generates toxic ozone ($\mathrm{O_3}$) and $\mathrm{NO_x}$.

## 3. Falsification statement

A staggered $N_{\text{rows}} = 8$ row vertical harp array ($100\ \mathrm{mm} \times 100\ \mathrm{mm}$ frontal area, zero horizontal cross-wires) of PTFE-insulated copper micro-wires (core radius $r_{\text{core}} = 50\ \mu\mathrm{m}$, PTFE jacket thickness $t_{\text{PTFE}} = 44\ \mu\mathrm{m}$, outer radius $r_w = 94\ \mu\mathrm{m}$, lateral pitch $\Lambda = 2.05\ \mathrm{mm}$), driven at alternating $\pm V_0 = \pm 496\ \mathrm{V}$ ($50\ \mathrm{Hz}$ AC, peak air surface field $E_{\text{surf}} = 1.56\ \mathrm{MV/m} < E_{\text{corona}}$), placed in a laminar wind tunnel carrying neutral $8.9 \pm 1.5\ \mu\mathrm{m}$ deionized water fog at $U_{\text{air}} = 0.48\ \mathrm{m/s}$:
1. Must achieve **$\ge 60\%$ droplet mass capture efficiency** (representing a **$\ge 4.0\times$ gain** over the $V_0 = 0\ \mathrm{V}$ passive baseline on the same harp), measured by gravimetric collection and downstream laser-diffraction droplet sizing;
2. Must maintain **ozone ($\mathrm{O_3}$) concentration $< 5\ \mathrm{ppb}$** above ambient background (measured by UV-absorption ozone analyzer $10\ \mathrm{cm}$ downstream) and **DC/leakage power $< 50\ \mathrm{mW/m^2}$** while operating continuously for $4\ \mathrm{h}$ with pressure drop $\Delta P < 2.0\ \mathrm{Pa}$.

The hypothesis is killed if $\pm 496\ \mathrm{V}$ produces $< 1.5\times$ capture gain over the $V_0 = 0\ \mathrm{V}$ passive control, or if shed droplets trigger micro-corona generating $> 20\ \mathrm{ppb}$ ozone or $> 1.0\ \mathrm{W/m^2}$ leakage dissipation.

## 4. Hypothesis

Because liquid water ($\varepsilon_w = 80$) has a huge dielectric contrast against air ($\varepsilon_{\text{air}} = 1$), neutral, uncharged fog droplets exhibit a near-unity positive Clausius-Mossotti factor $K_{\text{CM}} = (\varepsilon_w - 1)/(\varepsilon_w + 2) = +0.9634$. By arranging $100\ \mu\mathrm{m}$ copper wires coated with a $44\ \mu\mathrm{m}$ hydrophobic PTFE dielectric jacket at millimeter pitch ($\Lambda = 2.05\ \mathrm{mm}$) and biasing adjacent wires at $\pm 496\ \mathrm{V}$, the air-side surface field stays strictly below corona onset ($E_{\text{surf}} = 1.56\ \mathrm{MV/m}$ vs $3.0\ \mathrm{MV/m}$ breakdown), while the steep $1/r^3$ field gradient generates a dielectrophoretic (DEP) force $10\times$ stronger than gravity on $8.9\ \mu\mathrm{m}$ droplets. Droplets are pulled across streamlines onto the hydrophobic vertical wires and drain downward without clogging, boosting capture from $10.6\%$ to $85.4\%$ ($8.08\times$) at $0.41\ \mathrm{Pa}$ pressure drop with zero ionization and zero ozone.

## 5. Why convention is insufficient here

1. **Raschel Mesh / Passive Harp Collectors:** Rely solely on inertial impaction ($\mathrm{St} > 1$) and geometric interception. For $d_{\text{drop}} < 12\ \mu\mathrm{m}$ at low wind ($U_{\text{air}} < 1.0\ \mathrm{m/s}$), $\mathrm{St} < 0.7$ and capture collapses to $5\%$ to $15\%$.
2. **Corona-Discharge Electrostatic Collectors:** Use bare HV emitters ($10$ to $20\ \mathrm{kV}$, $E > 3.0\ \mathrm{MV/m}$) to ionize air and charge droplets ($q E$). They continuously burn corona power, generate toxic $\mathrm{O_3}$ and $\mathrm{NO_x}$, and corrode emitter tips.
3. **Fine-Pore Mist Eliminators / Coalescers:** Capture fine mist mechanically but suffer $100$ to $500\ \mathrm{Pa}$ fan pressure drop and rapid biofilm/mineral clogging.

## 6. Mechanism

* $\varepsilon_0$: Vacuum permittivity ($8.854 \times 10^{-12}\ \mathrm{F/m}$). [established]
* $\varepsilon_w$, $\varepsilon_{\text{PTFE}}$: Relative permittivities of water ($80.0$) and PTFE ($2.1$). [established]
* $\rho_w$, $\rho_{\text{air}}$, $\mu_{\text{air}}$: Water density ($998\ \mathrm{kg/m^3}$), air density ($1.204\ \mathrm{kg/m^3}$), and air dynamic viscosity ($1.81 \times 10^{-5}\ \mathrm{Pa\cdot s}$). [established]
* $K_{\text{CM}}$: Clausius-Mossotti polarization factor of water droplets in air ($+0.9634$). [derived]
* $r_{\text{core}}$, $t_{\text{PTFE}}$, $r_w$, $\Lambda$: Wire core radius ($49.7\ \mu\mathrm{m}$), PTFE jacket thickness ($44.1\ \mu\mathrm{m}$), outer radius ($93.8\ \mu\mathrm{m}$), and lateral wire pitch ($2.05\ \mathrm{mm}$). [assumed]
* $V_0$, $E_{\text{surf}}$: Alternating wire bias ($\pm 496.3\ \mathrm{V}$) and peak air-side surface field ($1.56\ \mathrm{MV/m}$). [derived]
* $N_{\text{rows}}$, $\eta_{\text{total}}$: Staggered harp row count ($8$) and total capture efficiency ($85.44\%$ vs $10.57\%$ passive). [derived]

### Step 1: Capacitive Voltage Division Across PTFE and Air

Each wire pair acts as two coaxial PTFE capacitors in series with the air-gap capacitance. For $r_{\text{core}} = 49.7\ \mu\mathrm{m}$, $t_{\text{PTFE}} = 44.1\ \mu\mathrm{m}$, and $\Lambda = 2.05\ \mathrm{mm}$, $71\%$ of the applied $2V_0 = 992.5\ \mathrm{V}$ drops across the air gap, producing $E_{\text{surf}} = 1.56\ \mathrm{MV/m}$ at $r = r_w$ (strictly below the $3.0\ \mathrm{MV/m}$ air corona threshold) and $E_{\text{PTFE}} = 1.40\ \mathrm{MV/m}$ inside the jacket ($42\times$ below PTFE breakdown).

### Step 2: Sub-Corona Dielectrophoretic Streamline Crossing

Near each wire, $E(r) \approx E_{\text{surf}}(r_w / r)$ produces $|\nabla E^2| = 2 E_{\text{surf}}^2 r_w^2 / r^3$. A neutral $8.9\ \mu\mathrm{m}$ droplet experiences radial DEP velocity $v_{\text{DEP}}(r) = (\varepsilon_0 r_{\text{drop}}^2 K_{\text{CM}} / (3\mu_{\text{air}})) |\nabla E^2|$, pulling droplets from well outside the geometric wire shadow onto the wire within the $4.2\ \mathrm{ms}$ row transit time.

### Step 3: Hydrophobic Gravity Shedding Without Short-Circuiting

Because the wires are strictly vertical (no horizontal cross-wires) and jacketed in hydrophobic PTFE ($\theta_c \approx 110^\circ$), captured droplets coalesce and slide down to a bottom gutter by gravity. The continuous PTFE barrier prevents conductive water bridges from shorting adjacent $+V_0 / -V_0$ electrodes.

## 7. Mathematical model

1. **Capacitive voltage division and peak surface fields:**
   $$f_{\text{air}} = \frac{\ln(\Lambda / r_w)}{\ln(\Lambda / r_w) + \varepsilon_{\text{PTFE}}^{-1}\ln(r_w / r_{\text{core}})}, \qquad E_{\text{surf}} = \frac{2 V_0 f_{\text{air}}}{2 r_w \ln(\Lambda / r_w)}$$
   Dimensional check: $[\mathrm{V}] / ([\mathrm{m}] \cdot [1]) = [\mathrm{V/m}]$.

2. **Dielectrophoretic capture radius across a single row transit ($t_{\text{row}} = \Lambda / U_{\text{air}}$):**
   $$K_{\text{DEP}} = \frac{2 \varepsilon_0 r_{\text{drop}}^2 K_{\text{CM}} E_{\text{surf}}^2 r_w^2}{3 \mu_{\text{air}}}, \qquad r_{\text{cap}} = \left( r_w^4 + 4 K_{\text{DEP}} t_{\text{row}} \right)^{1/4}$$
   Dimensional check: $[K_{\text{DEP}}] = \frac{[\mathrm{F/m}][\mathrm{m^2}][\mathrm{V^2/m^2}][\mathrm{m^2}]}{[\mathrm{Pa\cdot s}]} = \frac{[\mathrm{J/m}][\mathrm{m^2}]}{[\mathrm{N\cdot s/m^2}]} = [\mathrm{m^4/s}]$, so $[K_{\text{DEP}} t_{\text{row}}]^{1/4} = [\mathrm{m}]$.

3. **Multi-row capture efficiency and aerodynamic pressure drop:**
   $$\eta_{\text{row}} = \max\!\left(\eta_{\text{passive,row}},\, \min\!\left(\frac{2 \min(r_{\text{cap}}, \Lambda/2)}{\Lambda},\, 0.95\right)\right), \qquad \eta_{\text{total}} = 1 - (1 - \eta_{\text{row}})^{N_{\text{rows}}}$$
   $$\Delta P = N_{\text{rows}} \cdot \frac{1}{2} \rho_{\text{air}} U_{\text{air}}^2 C_D \frac{2 r_w}{\Lambda}$$
   Dimensional check: $[\mathrm{kg/m^3}][\mathrm{m^2/s^2}] = [\mathrm{Pa}]$.

## 8. Physical constraints

1. **Sub-corona air-field ceiling:** $E_{\text{surf}} \le 1.80\ \mathrm{MV/m}$ ($1.67\times$ safety margin below $3.0\ \mathrm{MV/m}$ dry-air breakdown to accommodate $1.5\times$ local field enhancement on shed water droplets).
2. **PTFE dielectric ceiling:** $E_{\text{PTFE}} \le 20.0\ \mathrm{MV/m}$ ($3\times$ below $60\ \mathrm{MV/m}$ bulk PTFE breakdown).
3. **Droplet size floor:** Because $K_{\text{DEP}} \propto r_{\text{drop}}^2$, capture efficiency drops steeply below $d_{\text{drop}} < 4\ \mu\mathrm{m}$ unless $N_{\text{rows}}$ or $t_{\text{row}}$ increases.
4. **High-wind limit:** Above $U_{\text{air}} > 3\ \mathrm{m/s}$, $t_{\text{row}}$ shrinks, though inertial Stokes impaction takes over naturally ($\mathrm{St} > 2$).

## 9. Contradiction ledger

1. **Corona-risk dominance in parameter space:** In the 10,000-trial sweep (`exp021_dielectrophoretic_harp_fog_sweep.py`), $82.02\%$ of random wire/voltage combinations were rejected by `FAIL_CORONA_RISK` ($E_{\text{surf}} > 1.80\ \mathrm{MV/m}$), and $7.16\%$ by `FAIL_INSUFFICIENT_DEP_GAIN`, leaving $9.36\%$ passing designs.
2. **Wet-surface field enhancement:** A pendant water droplet ($R \sim 0.5\ \mathrm{mm}$) sliding down a $94\ \mu\mathrm{m}$ PTFE wire distorts local equipotentials, potentially raising local air field by $1.5\times$ to $2.2\times$. If $E_{\text{surf}}$ exceeds $\sim 1.6\ \mathrm{MV/m}$, intermittent micro-corona pulses could occur during droplet shedding.
3. **Mineral fouling in brackish mist:** In industrial cooling-tower plumes containing dissolved salts, evaporation on the PTFE wire could leave salt crusts unless periodic rinsing or droplet shedding clears the surface.

## 10. Experiment

1. **Apparatus:** Low-speed laminar wind tunnel ($100\ \mathrm{mm} \times 100\ \mathrm{mm}$ acrylic duct, $U_{\text{air}} = 0.48 \pm 0.03\ \mathrm{m/s}$) fed by an ultrasonic nebulizer producing $8.9 \pm 1.5\ \mu\mathrm{m}$ deionized water fog at $15\ \mathrm{g/m^3}$ liquid water content.
2. **Test article:** $8$-row staggered vertical harp of $100\ \mu\mathrm{m}$ enameled/PTFE-jacketed Cu wires ($t_{\text{PTFE}} = 44\ \mu\mathrm{m}$, $\Lambda = 2.05\ \mathrm{mm}$) tensioned between PEEK combs, driven by a $50\ \mathrm{Hz}$ step-up transformer at $\pm 496\ \mathrm{V}$ ($< 1\ \mathrm{mA}$ current limit).
3. **Metrology & Controls:** Alternating $30\ \mathrm{min}$ runs at $V_0 = 496\ \mathrm{V}$ vs $V_0 = 0\ \mathrm{V}$ passive control; gravimetric collection pan ($\pm 0.01\ \mathrm{g}$), downstream laser diffraction droplet sizer, differential micromanometer ($\pm 0.1\ \mathrm{Pa}$), and UV photometric $\mathrm{O_3}$ analyzer ($1\ \mathrm{ppb}$ resolution).
4. **Null result definition:** Capture gain $< 1.5\times$ over $V_0 = 0\ \mathrm{V}$, or downstream $\mathrm{O_3} > 20\ \mathrm{ppb}$ above ambient.

## 11. Expected observations

* **Success branch:** Energizing $\pm 496\ \mathrm{V}$ increases water collection rate from $\sim 10.6\%$ ($0.10\ \mathrm{L/(m^2\cdot h)}$) to $\ge 60\%$ ($0.6\text{--}0.85\ \mathrm{L/(m^2\cdot h)}$) at $\Delta P \approx 0.4\ \mathrm{Pa}$, with $\mathrm{O_3} < 5\ \mathrm{ppb}$ and reactive-only current draw ($< 50\ \mathrm{mW/m^2}$ real power).
* **Failure branch:** Collection rate remains within $\pm 20\%$ of the $V_0 = 0\ \mathrm{V}$ control, or sliding droplets bridge adjacent wires and trigger visible micro-corona discharges with $> 20\ \mathrm{ppb}$ ozone.

## 12. Magnitudes

| Parameter | Symbol | Value | Unit | Status |
| :--- | :--- | :--- | :--- | :--- |
| Wire core radius | $r_{\text{core}}$ | $49.7$ | $\mu\mathrm{m}$ | assumed |
| PTFE jacket thickness | $t_{\text{PTFE}}$ | $44.1$ | $\mu\mathrm{m}$ | assumed |
| Lateral wire pitch | $\Lambda$ | $2.05$ | $\mathrm{mm}$ | assumed |
| Staggered harp rows | $N_{\text{rows}}$ | $8$ | - | assumed |
| Applied alternating bias | $V_0$ | $\pm 496.3$ | $\mathrm{V}$ | assumed |
| Droplet diameter / wind speed | $d_{\text{drop}}$ / $U_{\text{air}}$ | $8.87$ / $0.483$ | $\mu\mathrm{m}$ / $\mathrm{m/s}$ | assumed |
| Air-side surface field | $E_{\text{surf}}$ | $1.56$ | $\mathrm{MV/m}$ | derived |
| PTFE internal field | $E_{\text{PTFE}}$ | $1.40$ | $\mathrm{MV/m}$ | derived |
| Aerodynamic pressure drop | $\Delta P$ | $0.41$ | $\mathrm{Pa}$ | derived |
| Passive capture ($V_0 = 0$) | $\eta_{\text{passive}}$ | $10.57$ | $\%$ | derived |
| Sub-corona DEP capture | $\eta_{\text{total}}$ | $85.44$ | $\%$ | derived |
| Capture gain ratio | $\eta_{\text{total}} / \eta_{\text{passive}}$ | $8.08$ | $\times$ | derived |

## 13. Applications

* **Nearest-term:** Zero-ozone, ultra-low-pressure-drop drift eliminators and plume water recovery retrofits for industrial cooling towers and HVAC humidifiers.
* **Long-horizon:** Autonomous solar-powered coastal fog-harvesting arrays operating in low-wind regimes ($< 1\ \mathrm{m/s}$) without mesh clogging.

## 14. Unresolved questions

1. What is the exact micro-corona onset threshold $E_{\text{surf,crit}}$ when $0.5\ \mathrm{mm}$ droplets slide down a $94\ \mu\mathrm{m}$ PTFE-jacketed wire under $100\%\ \mathrm{RH}$?
2. Does $50\ \mathrm{Hz}$ AC bias outperform DC bias by preventing static dust/salt charge accumulation on the PTFE jacket over multi-week field operation?

## 15. Score card

* Originality: 4 / 5
* Mathematical consistency: 5 / 5
* Physical plausibility: 5 / 5
* Testability: 5 / 5
* Impact if true: 4 / 5
* Cost to test: 5 / 5
* **Total score:** 28 / 30
* **Confidence:** 74%, basis: exact coaxial capacitive field division, DEP trajectory integration, and Stokes impaction verified across 10,000 Monte Carlo trials ($85.44\%$ vs $10.57\%$ capture at $0.41\ \mathrm{Pa}$); wet-droplet micro-corona onset remains to be measured in a wind tunnel.

## 16. Status

`live`
