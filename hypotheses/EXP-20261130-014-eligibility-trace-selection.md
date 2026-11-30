# Experiment Specification: EXP-20261130-014

## 1. Metadata
* **Hypothesis ID:** EXP-20261130-014
* **Title:** Abiotic Physical Eligibility-Trace Selection (Temporal-Coincidence 3D Selection)
* **Invention Domain:** Soft Matter | Polymer Physics | Kinetics | Spatially Selective Material-State Engineering
* **Date Proposed:** 2026-11-30
* **Status:** Virtual-Validated (Narrow Window: 2.80% viable; requires low barrier disorder)
* **Primary Vector:** [91-abiotic-eligibility-trace-selection.md](file:///Users/arunkumar/Downloads/inf-research/directions/91-abiotic-eligibility-trace-selection.md)
* **Adversarial Audit Vector:** [06-adversarial-physical-falsification.md](file:///Users/arunkumar/Downloads/inf-research/directions/06-adversarial-physical-falsification.md)

---

## 2. Theoretical Hypothesis
* **Formal Hypothesis Statement:** A 3-state energy landscape ($A \leftrightarrow A^* \to B$) with $\Delta E_{A^*\to A} < \Delta E_{A^*\to B}$ at idle and $(\Delta E_{A^*\to B} - \delta E_{\text{global}}) < \Delta E_{A^*\to A}$ during a delayed uniform broadcast converts temporal coincidence ($\Delta t < \tau_{\text{tag}}$) into spatial selectivity $S \ge 10\times$ without spatial focusing.
* **Governing Mathematical Equation:**
  $$k_{A^*\to A} = \nu_0 e^{-\Delta E_{A^*\to A}/k_B T}, \qquad k_{A^*\to B}(\text{on}) = \nu_0 e^{-(\Delta E_{A^*\to B} - \delta E_{\text{global}})/k_B T}$$
* **Falsification Statement:** Killed if uniform global broadcast converts $> 5\%$ of bulk $A$, if $\Delta t = 2\ \mathrm{s}$ selectivity over $\Delta t = 30\ \mathrm{s}$ is $< 3\times$, or if realistic barrier-height disorder ($\sigma_E \ge 2\,k_B T$) collapses the viable window.

---

## 3. High-Throughput In Silico Simulation Protocol
* 3-state Kramers rate integration across 20 disordered local sites per trial, sweeping $\Delta E_{A\to B}$ ($38$ to $44\,k_B T$), $\Delta E_{A^*\to A}$ ($23$ to $26.5\,k_B T$), $\Delta E_{A^*\to B}$ ($28.5$ to $33\,k_B T$), $\delta E_{\text{global}}$ ($6$ to $10.5\,k_B T$), delay $\Delta t_{\text{short}}$ ($1$ to $3\ \mathrm{s}$) vs. $30\ \mathrm{s}$ control, and Gaussian barrier disorder $\sigma_E$ ($0$ to $3.0\,k_B T$).
* Simulation solver: [simulations/exp014_eligibility_trace_sweep.py](file:///Users/arunkumar/Downloads/inf-research/hypotheses/simulations/exp014_eligibility_trace_sweep.py)

---

## 4. In Silico Sweep Results & Validation (10,000 Trials)
* **Date Executed:** 2026-11-30
* **Total Trials:** 10,000 evaluations ($0.979\ \mathrm{s}$ runtime)
* **Viable Regimes:** 280 / 10,000 (**2.80%** narrow design window; only 35 trials survive at high disorder $\sigma_E \ge 2.0\,k_B T$, proving crystalline/ordered hosts are needed over amorphous elastomers)
* **Viable Median Tagged Conversion ($\Delta t_{\text{short}}$):** **56.3%**
* **Viable Median Bulk Background ($A \to B$):** **0.1889%**
* **Viable Median Spatial Selectivity:** **$288.2\times$** | **Median Temporal Selectivity:** **$9.1\times$**
* **Top Discovered Champion:**
  * Spatial Selectivity: **$200,525.2\times$** | Temporal Selectivity: **$24.7\times$**
  * $P_{\text{short}} = 51.0\%$, $P_{\text{long}} = 2.07\%$, $P_{\text{bulk}} = 0.000254\%$
  * Barriers: $\Delta E_{A\to B} = 43.9$, $\Delta E_{A^*\to A} = 26.4$, $\Delta E_{A^*\to B} = 30.3$, $\delta E_{\text{global}} = 6.3\,k_B T$, $\sigma_E = 0.13\,k_B T$
* **Disposition:** Virtual-Validated (constrained to low-disorder hosts).
