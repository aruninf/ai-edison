# Experiment Specification: EXP-20261202-021

## 1. Metadata
* **Hypothesis ID:** EXP-20261202-021
* **Title:** Sub-Corona Dielectrophoretic Harp Fog & Mist Harvester
* **Invention Domain:** Fluidics | Electrostatics | Atmospheric Water | Aerosol Capture
* **Date Proposed:** 2026-12-02
* **Status:** Virtual-Validated
* **Primary Vector:** [98-sub-corona-dielectrophoretic-harp-harvester.md](../directions/98-sub-corona-dielectrophoretic-harp-harvester.md)
* **Adversarial Audit Vector:** [06-adversarial-physical-falsification.md](../directions/06-adversarial-physical-falsification.md)

---

## 2. Theoretical Hypothesis
* **Formal Hypothesis Statement:** A staggered $N_{\text{rows}} = 8$ vertical harp of PTFE-insulated Cu micro-wires ($r_{\text{core}} = 49.7\ \mu\mathrm{m}$, $t_{\text{PTFE}} = 44.1\ \mu\mathrm{m}$, $\Lambda = 2.05\ \mathrm{mm}$) biased at $\pm 496.3\ \mathrm{V}$ operates strictly below air corona onset ($E_{\text{surf}} = 1.56\ \mathrm{MV/m} < 1.80\ \mathrm{MV/m}$ ceiling) while pulling neutral $8.87\ \mu\mathrm{m}$ water droplets ($K_{\text{CM}} = +0.9634$) across streamlines via $1/r^3$ dielectrophoresis, boosting capture from $10.57\%$ to $85.44\%$ ($8.08\times$) at $0.41\ \mathrm{Pa}$ pressure drop.
* **Governing Mathematical Equation:**
  $$r_{\text{cap}} = \left( r_w^4 + \frac{8 \varepsilon_0 r_{\text{drop}}^2 K_{\text{CM}} E_{\text{surf}}^2 r_w^2}{3 \mu_{\text{air}}} \frac{\Lambda}{U_{\text{air}}} \right)^{1/4}, \qquad \eta_{\text{total}} = 1 - (1 - \eta_{\text{row}})^{N_{\text{rows}}}$$
* **Falsification Statement:** Killed if $\pm 496\ \mathrm{V}$ produces $< 1.5\times$ capture gain over $V_0 = 0\ \mathrm{V}$ passive baseline on $8.9\ \mu\mathrm{m}$ fog at $0.48\ \mathrm{m/s}$, or if sliding droplets trigger micro-corona generating $> 20\ \mathrm{ppb}$ $\mathrm{O_3}$ or $> 1.0\ \mathrm{W/m^2}$ leakage power.

---

## 3. High-Throughput In Silico Simulation Protocol
* Coupled coaxial-capacitive voltage divider, aerodynamic Stokes impaction, and radial DEP trajectory solver evaluating sub-corona ceiling ($E_{\text{surf}} \le 1.80\ \mathrm{MV/m}$), PTFE dielectric margin ($\le 20.0\ \mathrm{MV/m}$), pressure drop ($\Delta P \le 25.0\ \mathrm{Pa}$), total capture ($\eta_{\text{total}} \ge 0.70$), and DEP gain ratio ($\ge 1.50\times$) across 10,000 Monte Carlo trials.
* Simulation solver: [simulations/exp021_dielectrophoretic_harp_fog_sweep.py](simulations/exp021_dielectrophoretic_harp_fog_sweep.py)

---

## 4. In Silico Sweep Results & Validation (10,000 Trials)
* **Date Executed:** 2026-12-02
* **Total Trials:** 10,000 evaluations ($0.100\ \mathrm{s}$ runtime)
* **Pass Rate:** 936 / 10,000 ($9.36\%$)
* **Failure Breakdown:**
  * `FAIL_CORONA_RISK`: 8,202 ($82.02\%$)
  * `FAIL_INSUFFICIENT_DEP_GAIN`: 716 ($7.16\%$)
  * `FAIL_LOW_CAPTURE`: 138 ($1.38\%$)
  * `FAIL_HIGH_PRESSURE_DROP`: 7 ($0.07\%$)
  * `FAIL_GEOMETRY_OVERLAP`: 1 ($0.01\%$)
* **Champion Configuration:** $r_{\text{core}} = 49.7\ \mu\mathrm{m}$, $t_{\text{PTFE}} = 44.1\ \mu\mathrm{m}$, $\Lambda = 2.05\ \mathrm{mm}$, $V_0 = \pm 496.3\ \mathrm{V}$, $N_{\text{rows}} = 8$, $U_{\text{air}} = 0.483\ \mathrm{m/s}$, $d_{\text{drop}} = 8.87\ \mu\mathrm{m}$, $E_{\text{surf}} = 1.56\ \mathrm{MV/m}$, $E_{\text{PTFE}} = 1.40\ \mathrm{MV/m}$, $\Delta P = 0.41\ \mathrm{Pa}$, $\eta_{\text{passive}} = 10.57\%$, $\eta_{\text{total}} = 85.44\%$ ($8.08\times$ gain).
