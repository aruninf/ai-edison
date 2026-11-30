# Experiment Specification: EXP-20261130-015

## 1. Metadata
* **Hypothesis ID:** EXP-20261130-015
* **Title:** Wall-Localized Plug-Flow Inversion (h-BN Nano-Platelet DEP Sheath)
* **Invention Domain:** Fluidics | Rheology | Heat Transfer | Spatially Selective Material-State Engineering
* **Date Proposed:** 2026-11-30
* **Status:** Virtual-Validated
* **Primary Vector:** [90-wall-localized-plug-flow-inversion.md](file:///Users/arunkumar/Downloads/inf-research/directions/90-wall-localized-plug-flow-inversion.md)
* **Adversarial Audit Vector:** [06-adversarial-physical-falsification.md](file:///Users/arunkumar/Downloads/inf-research/directions/06-adversarial-physical-falsification.md)

---

## 2. Theoretical Hypothesis
* **Formal Hypothesis Statement:** Confining a $10\ \mathrm{kHz}$ AC electric field via interdigitated ITO electrodes ($\Lambda = 20$ to $80\ \mu\mathrm{m}$) to a thin wall sheath ($\delta_E = \Lambda / \pi$, $\lambda = \delta_E / h \le 0.12$) aligns $0.5\%$ to $2.5\%$ h-BN nano-platelets in dielectric PAO oil without pearl-chaining, yielding $Q_{\text{on}} / Q_{\text{off}} \ge 1.25\times$ with $< 0.05\ \mathrm{K}$ Joule heating.
* **Governing Mathematical Equation:**
  $$\frac{Q_{\text{on}}}{Q_{\text{off}}} = (1-\lambda)^3 + \beta\left[1 - (1-\lambda)^3\right], \qquad \delta_E = \frac{\Lambda}{\pi}$$
* **Falsification Statement:** Killed if platelet chaining parameter exceeds $1.5$, if $\Delta T_{\text{Joule}} > 0.05\ \mathrm{K}$, or if transparent-channel $\mu$-PIV measures $< 5\%$ near-wall velocity flattening.

---

## 3. High-Throughput In Silico Simulation Protocol
* Coupled electro-rheological-Poiseuille solver evaluating DEP alignment ratio ($U_{\text{DEP}} / k_B T$), pearl-chaining threshold, two-zone viscosity contrast $\beta$, volumetric flow gain, pressure drop reduction, and Joule heating across 10,000 parameter trials.
* Simulation solver: [simulations/exp015_plug_flow_inversion_sweep.py](file:///Users/arunkumar/Downloads/inf-research/hypotheses/simulations/exp015_plug_flow_inversion_sweep.py)

---

## 4. In Silico Sweep Results & Validation (10,000 Trials)
* **Date Executed:** 2026-11-30
* **Total Trials:** 10,000 evaluations ($0.019\ \mathrm{s}$ runtime)
* **Viable Regimes:** 2,938 / 10,000 (**29.38%** design window)
* **Viable Median Flow Gain ($Q_{\text{on}}/Q_{\text{off}}$):** **$1.474\times$** (**$-32.2\%$ $\Delta P$**)
* **Viable Median Sheath Fraction ($\lambda$):** **6.47%** | **Median Joule Heating:** **$0.00004\ \mathrm{K}$**
* **Top Discovered Champion:**
  * Flow Gain: **$1.966\times$** (**$-49.1\%$ $\Delta P$**, $\beta = 4.15$)
  * Geometry & Drive: $\Lambda_{\text{ITO}} = 59.3\ \mu\mathrm{m}$, $h = 164.3\ \mu\mathrm{m}$, $V_{\text{rms}} = 88.1\ \mathrm{V}$, $\phi = 0.52\%$
  * Stability Metrics: $U_{\text{DEP}} / k_B T = 6.53$, chaining parameter $= 0.68$ ($< 1.5$ threshold), $\Delta T_{\text{Joule}} = 0.00022\ \mathrm{K}$
* **Disposition:** Virtual-Validated.
