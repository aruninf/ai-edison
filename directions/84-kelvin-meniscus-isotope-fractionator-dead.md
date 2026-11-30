# Vector 84: Kelvin-Meniscus Nanoporous Isotope Fractionator (Dead)

**Status:** dead (killed by thermodynamic scaling: Kelvin curvature isotope shift is $117\times$ weaker than bulk equilibrium evaporation at $298\ \mathrm{K}$ and acts in the opposing direction)
**Confidence:** 98%, basis: established surface tension, molar volume, and bulk vapor pressure values for $\mathrm{H_2O}$ and $\mathrm{D_2O}$ at $298.15\ \mathrm{K}$ substituted directly into the Kelvin equation yield an exact separation factor $\alpha_{\text{Kelvin}} = 1.00134$ versus bulk distillation $\alpha_{\text{bulk}} = 1.157$.

## 1. Name

The Kelvin-Meniscus Nanoporous Isotope Fractionator (Attempted Room-Temperature Heavy-Water Enrichment via Nanoscale Capillary Curvature)

## 2. Fundamental problem

Enrich heavy water ($\mathrm{D_2O}$ / $\mathrm{HDO}$) or $\mathrm{H_2^{18}O}$ from natural water at $298\ \mathrm{K}$ without $20,000\ \mathrm{kWh/kg}$ Girdler-sulfide chemical exchange or energy-intensive vacuum distillation.

## 3. Falsification statement

A $1.5\ \mathrm{nm}$ pore-radius nanoporous hydrophilic membrane equilibrated with liquid $\mathrm{H_2O}/\mathrm{D_2O}$ at $298.15\ \mathrm{K}$ must exhibit a curvature-driven vapor-pressure isotope separation factor $\alpha_{\text{Kelvin}} \ge 1.25$ (exceeding the bulk $298\ \mathrm{K}$ vapor-pressure ratio $\alpha_{\text{bulk}} = 1.157$) in order to justify a passive nanoporous cascade.

The hypothesis is killed if the Kelvin-equation shift $\Delta \ln(p/p_0)$ between $\mathrm{H_2O}$ and $\mathrm{D_2O}$ is $< 0.05$ ($\alpha_{\text{Kelvin}} < 1.05$).

## 4. Hypothesis

Confining water inside a $1.5\ \mathrm{nm}$ nanopore amplifies the small isotopic differences in surface tension ($\gamma$) and molar volume ($V_m$) through the exponential Kelvin factor $\exp(-2\gamma V_m / (r R T))$, shifting the equilibrium vapor pressure of $\mathrm{D_2O}$ relative to $\mathrm{H_2O}$ enough to drive room-temperature isotope fractionation.

## 5. Why convention is insufficient here

Conventional $\mathrm{D_2O}$ production relies on the Girdler-sulfide $\mathrm{H_2S}/\mathrm{H_2O}$ dual-temperature chemical exchange ($\alpha \approx 1.3$ at $30$ to $130\ ^\circ\mathrm{C}$, toxic $\mathrm{H_2S}$, massive towers) or bulk vacuum distillation ($\alpha = 1.157$ at $298\ \mathrm{K}$, requiring $\sim 10^3$ theoretical plates and high latent-heat reboiling).

## 6. Mechanism

* $r$: Nanopore radius ($1.5 \times 10^{-9}\ \mathrm{m}$). [assumed]
* $T$: Operating temperature ($298.15\ \mathrm{K}$). [assumed]
* $R$: Universal gas constant ($8.31446\ \mathrm{J/(mol\cdot K)}$). [established]
* $\gamma_{\mathrm{H2O}}, \gamma_{\mathrm{D2O}}$: Surface tension at $298.15\ \mathrm{K}$ ($71.99\ \mathrm{mN/m}$ and $71.87\ \mathrm{mN/m}$). [established]
* $V_{m,\mathrm{H2O}}, V_{m,\mathrm{D2O}}$: Liquid molar volume at $298.15\ \mathrm{K}$ ($18.069\ \mathrm{cm^3/mol}$ and $18.134\ \mathrm{cm^3/mol}$). [established]
* $p_{0,\mathrm{H2O}}, p_{0,\mathrm{D2O}}$: Bulk saturation vapor pressures at $298.15\ \mathrm{K}$ ($3.169\ \mathrm{kPa}$ and $2.739\ \mathrm{kPa}$). [established]
* $\alpha_{\text{Kelvin}}$: Curvature-induced separation factor ($1.00134$). [derived]

## 7. Mathematical model

By the Kelvin equation for a wetting meniscus of radius $r$:
$$\ln\left(\frac{p(r)}{p_0}\right) = -\frac{2 \gamma V_m}{r R T}$$
Dimensional check: $[\mathrm{N/m}][\mathrm{m^3/mol}] / ([\mathrm{m}][\mathrm{J/(mol\cdot K)}][\mathrm{K}]) = [\mathrm{J/mol}]/[\mathrm{J/mol}] = 1$. Valid.

Evaluating $\gamma V_m$ at $298.15\ \mathrm{K}$:
* $(\gamma V_m)_{\mathrm{H2O}} = (71.99\times 10^{-3})(18.069\times 10^{-6}) = 1.3008\times 10^{-6}\ \mathrm{J\cdot m/mol}$
* $(\gamma V_m)_{\mathrm{D2O}} = (71.87\times 10^{-3})(18.134\times 10^{-6}) = 1.3033\times 10^{-6}\ \mathrm{J\cdot m/mol}$
* $\Delta(\gamma V_m) = +2.5\times 10^{-9}\ \mathrm{J\cdot m/mol}$ ($0.19\%$)

With $r R T = (1.5\times 10^{-9})(8.31446)(298.15) = 3.718\times 10^{-6}\ \mathrm{J\cdot m/mol}$:
$$\Delta \ln\left(\frac{p}{p_0}\right) = \frac{2 \times 2.5\times 10^{-9}}{3.718\times 10^{-6}} = 0.00134 \implies \alpha_{\text{Kelvin}} = e^{0.00134} = 1.00134$$

## 8. Physical constraints

1. **Pore-Size Floor:** Reducing $r$ below $1.0\ \mathrm{nm}$ ($\sim 3$ water molecular diameters) breaks continuum surface tension and enters molecular sieving, where $\mathrm{H_2O}$ and $\mathrm{D_2O}$ have identical kinetic diameters ($0.275\ \mathrm{nm}$).
2. **Bulk Baseline Dominance:** Bulk saturation vapor pressure ratio $\alpha_{\text{bulk}} = 3.169 / 2.739 = 1.157$ ($15.7\%$) dominates the Kelvin shift ($0.134\%$) by $117\times$.

## 9. Contradiction ledger

1. **Killing Blow (Magnitude Failure):** The isotopic difference in $\gamma V_m$ ($0.19\%$) is far too small to be amplified by $r = 1.5\ \mathrm{nm}$ capillary curvature; $\alpha_{\text{Kelvin}} = 1.00134$ is $117\times$ weaker than simple bulk evaporation at $298\ \mathrm{K}$ and opposes it slightly.

## 10. Experiment

Not warranted. Falsified analytically in Phase 3/4 before hardware fabrication.

## 11. Expected observations

* **Failure Branch (Confirmed):** Any nanoporous vapor-equilibration stage at $r = 1.5\ \mathrm{nm}$ measures net $\alpha \approx 1.155$, indistinguishable from bulk evaporation ($1.157$).

## 12. Magnitudes

| Parameter | Bulk Evaporation ($298\ \mathrm{K}$) | Kelvin Meniscus Shift ($r = 1.5\ \mathrm{nm}$) | Units |
| :--- | :--- | :--- | :--- |
| Separation Factor ($\alpha$) | $1.157$ | $1.00134$ | dimensionless |
| Fractional Enrichment per Stage | $15.7\%$ | $0.134\%$ | percent |

## 13. Applications

None. Preserved as a negative result to prevent wasted experimental effort on capillary-curvature isotope cascades.

## 14. Unresolved questions

None. The continuum Kelvin mechanism is closed.

## 15. Score card

* **Originality:** 4 / 5
* **Mathematical consistency:** 5 / 5
* **Physical plausibility:** 0 / 5 (killed by $0.134\%$ magnitude)
* **Testability:** 5 / 5
* **Impact if true:** 5 / 5
* **Cost to test:** 5 / 5
* **Total Score:** 24 / 30 (dead)
* **Confidence:** 98%, basis: exact substitution of established $\mathrm{H_2O}/\mathrm{D_2O}$ physical constants into the Kelvin equation yields $\alpha_{\text{Kelvin}} = 1.00134$.

## 16. Status

**dead** (killed by thermodynamic scaling: $0.134\%$ Kelvin curvature shift is $117\times$ weaker than bulk $298\ \mathrm{K}$ evaporation).
