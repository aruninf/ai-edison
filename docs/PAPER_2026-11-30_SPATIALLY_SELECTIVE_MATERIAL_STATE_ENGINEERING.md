# Spatially Selective Material-State Engineering: Controlling Macroscopic Transport by Confining Physical Perturbations to Microscopic Boundaries

**Date:** 2026-11-30
**Repository:** `inf-research` (AI Edison Discovery Engine)
**Status:** Preprint / Working Research Paper (Vectors 83 to 90; Simulation `EXP-20261130-013`)

> **Terminology Note:** *Spatially selective material-state engineering* is used here as a working research label to unify the mechanisms below, not as a claim of a new scientific field.

---

## Abstract

Conventional materials engineering alters macroscopic device performance by modifying the entire bulk material (alloying, bulk heating, turbulent mixing, or uniform electric fields), paying quadratic or volumetric energy penalties across the inactive core. This paper investigates an alternative physical principle: **spatially selective material-state engineering**, in which a small, localized external signal or geometric constraint alters the physical state of only a microscopic boundary region ($10\ \mathrm{nm}$ to $200\ \mu\mathrm{m}$), while the surrounding bulk retains its original properties. Using a two-stage discovery protocol (Phase 0: Dropped-Term Audit; Phase 0.5: Cross-Domain Synthesis), we derive and stress-test four positive mechanisms and two falsified negative results across fluid transport, thermal switching, interfacial phase change, and solid-state stochastic logic. As the primary experimental target for rapid laboratory validation, we present **Wall-Localized Plug-Flow Inversion** (Vector 90), where an interdigitated transparent indium-tin-oxide (ITO) electrode array ($\Lambda = 40\ \mu\mathrm{m}$) confines a $10\ \mathrm{kHz}$ AC electric field to a $\delta_E = 12.7\ \mu\mathrm{m}$ wall sheath ($5.1\%$ of a $500\ \mu\mathrm{m}$ channel half-height), aligning $1.5\ \mathrm{vol\%}$ hexagonal boron nitride (h-BN) nano-platelets in dielectric oil ($\sigma < 10^{-8}\ \mathrm{S/m}$) to yield a predicted $+46\%$ laminar flow gain ($-31.5\%$ pressure drop) with $< 0.002\ \mathrm{K}$ Joule heating. We pair this experimental design with a 10,000-trial Monte Carlo validation of a load-bypassing vacuum thermal firewall (`EXP-20261130-013`, $572.8\times$ median switching ratio) and explicitly preserve two analytically killed hypotheses (Kelvin-meniscus isotope fractionation and overdamped condensate quadrupole unjamming) to bound the viable parameter space.

---

## 1. Introduction and Discovery Methodology

### 1.1 Limitations of Bulk Perturbation
Across transport and reaction engineering, macroscopic bottlenecks typically live inside thin interfacial zones:
* In laminar pipe flow ($Re < 2,000$), momentum and thermal resistance reside in the near-wall shear boundary layer, yet turbulence generators disturb the entire core flow, multiplying friction factor $f$ by $3\times$ to $10\times$.
* In battery thermal management, runaway heat originates at a $0.8\ \mathrm{mm}$ cell-to-cell interface, yet static aerogel barriers insulate the cell permanently during normal charging.
* In CMOS transistors ($V_{dd} = 0.7\ \mathrm{V}$), switching energy $C V_{dd}^2$ is spent overpowering broadband $300\ \mathrm{K}$ thermal noise across the entire device rather than shaping the local phonon bath.

### 1.2 Protocol: Phase 0 and Phase 0.5
To avoid incremental device variations, all candidates in this study were generated under the hardened discovery protocol in [RESEARCH_PROTOCOL.md](file:///Users/arunkumar/Downloads/inf-research/RESEARCH_PROTOCOL.md):
1. **Phase 0 (Unnoticed-Reality and Dropped-Term Audit):** Inspect standard continuum equations (Poiseuille, Hertz-Knudsen, Fourier, Duhamel-Neumann, Kramers) for dropped cross-terms such as strain gradients ($\nabla \boldsymbol{\varepsilon}$), surface-dipole alignment ($\boldsymbol{\mu}\cdot\mathbf{E}$), and spatial viscosity stratification ($\eta(y)$).
2. **Phase 0.5 (Cross-Domain Synthesis):** Collide two unrelated physical domains so one domain supplies the missing constraint of the other (for example, pairing biological $2$ to $3\,k_B T$ stochastic switching with solid-state phononic bandgaps).
3. **Adversarial Falsification and Carcass Retention:** State quantitative kill criteria before deriving hardware, check dimensional consistency and $k_B T$ / damping bounds, and publish killed hypotheses alongside surviving ones.

---

## 2. Core Research Question and Unifying Principle

**Central Question:** *Can a small external signal or boundary geometry change the effective physical state of only a microscopic region ($< 5\%$ of system volume), while the surrounding bulk retains its original properties?*

| System | Local Control Signal | Perturbed Microscopic Region | Unperturbed Bulk State | Key Outcome |
| :--- | :--- | :--- | :--- | :--- |
| **Vector 90** (Fluidics) | $10\ \mathrm{kHz}$ interdigitated AC field ($60\ \mathrm{V}$) | $\delta_E = 12.7\ \mu\mathrm{m}$ wall sheath ($5.1\%$ of $h$) | Core PAO oil ($\eta_{\text{core}} = 15\ \mathrm{mPa\cdot s}$) | $+46\%$ flow / $-31.5\%$ $\Delta P$ |
| **Vector 83** (Thermal) | $115$ to $130\ ^\circ\mathrm{C}$ snap-buckling | $180\ \mu\mathrm{m}$ retracted Cu shunt gap | $1\%$ YSZ pillars bearing $200\ \mathrm{kPa}$ load | $572.8\times$ median switching ratio |
| **Vector 85** (Phase Change) | $\pm 500\ \mathrm{V}$ apex field ($15\ \mathrm{nm}$ meniscus) | $0.5\ \mathrm{nm}$ interfacial dipole layer | Bulk $298\ \mathrm{K}$ degassed water | $1.45\times$ polarity flux asymmetry |
| **Vector 86** (Thermoelastic) | $10^5\ \mathrm{m^{-1}}$ static curvature | $100\ \mathrm{nm}$ $\mathrm{SrTiO_3}$ nanobeam | Macroscopic bulk $\mathrm{SrTiO_3}$ | Curvature-reversing transverse $\Delta T_z$ |
| **Vector 87** (Computing) | $0.50\ \mathrm{THz}$ defect-mode phonon bath | $15\ \mathrm{nm}$ ferroelectric dot in $\mathrm{Si/Ge}$ gap | $300\ \mathrm{K}$ lattice outside passband | $3,403\times$ lower electrical $C V^2$ |
| **Vector 88** (Biophysics) | $10\ \mathrm{kHz}$ shear ($\gamma_0 = 10^{-2}$) | $\ge 1.0\ \mu\mathrm{m}$ organelle/aggregate cages | $10\ \mathrm{nm}$ enzymes (unaffected) | $2.33\,k_B T$ cage-breaking work |

---

## 3. Primary Experimental Target: Wall-Localized Plug-Flow Inversion (Vector 90)

Vector 90 ([90-wall-localized-plug-flow-inversion.md](file:///Users/arunkumar/Downloads/inf-research/directions/90-wall-localized-plug-flow-inversion.md)) is selected as the immediate experimental proof-of-concept because a transparent glass/ITO microchannel permits direct optical observation of the velocity profile $u(y)$ via micro-Particle Image Velocimetry ($\mu$-PIV).

### 3.1 Governing Equations
Alternating $+V/-V$ interdigitated electrodes of spatial period $\Lambda = 40\ \mu\mathrm{m}$ on the channel walls produce an electric field decaying exponentially into the fluid:
$$E(y) = E_0 \exp\left(-\frac{\pi y}{\Lambda}\right), \qquad \delta_E = \frac{\Lambda}{\pi} = 12.7\ \mu\mathrm{m}$$
At $y = 40\ \mu\mathrm{m}$, $E$ drops to $0.043\,E_0$ ($E^2$ drops by $535\times$). Inside the $\delta_E$ wall sheath of a $H = 500\ \mu\mathrm{m}$ channel ($h = 250\ \mu\mathrm{m}$, sheath fraction $\lambda = \delta_E / h = 0.051$), dielectrophoretic alignment of $1.5\ \mathrm{vol\%}$ h-BN nano-platelets reduces local viscosity from $\eta_{\text{core}} = 15\ \mathrm{mPa\cdot s}$ to $\eta_{\text{wall}} = \eta_{\text{core}} / \beta$. Integrating the two-zone laminar momentum equation gives the volumetric flow gain at fixed pressure gradient:
$$\frac{Q_{\text{on}}}{Q_{\text{off}}} = (1 - \lambda)^3 + \beta\left[1 - (1 - \lambda)^3\right] \approx 1 + 3\lambda(\beta - 1)$$
For $\lambda = 0.051$ and $\beta = 4.0$, $Q_{\text{on}} / Q_{\text{off}} = 1.46$ ($+46\%$ flow rate, or $-31.5\%$ pressure drop $\Delta P$ at fixed $Q$). Using low-conductivity PAO carrier oil ($\sigma < 10^{-8}\ \mathrm{S/m}$) bounds volumetric Joule heating to $\dot{q} < 9.0 \times 10^4\ \mathrm{W/m^3}$ ($\Delta T_{\text{Joule}} < 0.002\ \mathrm{K}$ over a $50\ \mathrm{ms}$ residence time).

### 3.2 Transparent-Channel Falsification Protocol
* **Test Article:** $500\ \mu\mathrm{m} \times 5.0\ \mathrm{mm} \times 40\ \mathrm{mm}$ borosilicate glass microchannel with photolithographic ITO interdigitated electrodes ($\Lambda = 40\ \mu\mathrm{m}$) on top and bottom inner walls.
* **Metrology:** $\mu$-PIV with $1.0\ \mu\mathrm{m}$ fluorescent tracers at $y = 5, 10, 25, 50, 250\ \mu\mathrm{m}$, differential pressure transducer ($0$ to $50\ \mathrm{kPa}$), and IR thermography.
* **Kill Criteria:** Hypothesis is falsified if applying $60\ \mathrm{V}_{\text{rms}}$ at $10\ \mathrm{kHz}$ **increases** $\Delta P$ (indicating vertical $E_y$ platelet pearl-chaining) or shifts near-wall velocity $u(10\ \mu\mathrm{m})$ by $< 5\%$.

---

## 4. In Silico Validation and Theoretical Extensions

### 4.1 Load-Bypassing Vacuum-Gap Thermal Firewall (Vector 83, `EXP-20261130-013`)
To test spatial decoupling in thermal-mechanical systems, a 10,000-trial Monte Carlo sweep ([exp013_thermal_firewall_sweep.py](file:///Users/arunkumar/Downloads/inf-research/hypotheses/simulations/exp013_thermal_firewall_sweep.py)) evaluated a $0.80\ \mathrm{mm}$ evacuated stainless-steel foil ($P_{\text{vac}} \le 5.0\ \mathrm{Pa}$) separating $0.5\%$ to $2.0\%$ area-fraction $\mathrm{ZrO_2}$ load-bearing pillars from $15\%$ to $35\%$ area-fraction copper shunt blocks mounted on pre-buckled Invar-36/MnCuNi bimorph springs:
* **Viable Design Window:** `4,324 / 10,000` trials (`43.24%`) in `0.038 s`.
* **Median Performance:** $U_{\text{on}} = 17,472.6\ \mathrm{W/(m^2\cdot K)}$, $U_{\text{off}} = 31.69\ \mathrm{W/(m^2\cdot K)}$ at $600\ ^\circ\mathrm{C}$, switching ratio **$572.8\times$**, snap stroke $179.8\ \mu\mathrm{m}$, diffusion response $0.44\ \mathrm{ms}$.
* **Top Champion:** **$3,193.2\times$** switching ratio ($U_{\text{on}} = 46,626.8\ \mathrm{W/(m^2\cdot K)}$, $U_{\text{off}} = 14.60\ \mathrm{W/(m^2\cdot K)}$) under $199.6\ \mathrm{kPa}$ pack clamping.

### 4.2 Interfacial, Geometric, and Stochastic Extensions
* **Vector 85 (Interfacial Dipole Evaporation):** Predicts a $1.45\times$ $+V/-V$ polarity asymmetry in evaporation flux at $15\ \mathrm{nm}$ water menisci ($E_{\text{tip}} = 5.0 \times 10^8\ \mathrm{V/m}$, $\Delta U_{\text{dip}} = 464\ \mathrm{J/mol}$), while showing that macroscopic flat air-water interfaces are limited to $< 0.6\%$ by gas breakdown.
* **Vector 86 (Flexo-Thermal Coupling):** Formulates the Onsager-reciprocal $\nabla^2 \mathbf{u}$ heat-stress cross-term in curved paraelectric $\mathrm{SrTiO_3}$ nanobeams ($t = 100\ \mathrm{nm}$, $R_c = 10\ \mu\mathrm{m}$).
* **Vector 87 and Vector 89 (Sub-$k_B T$ Stochastic Computing):** Vector 89 formalizes $2$ to $3\,k_B T$ thermal-assist barrier crossing in biological ion channels ($687\times$ lower $C V^2$ than $0.7\ \mathrm{V}$ CMOS); Vector 87 maps this onto a $15\ \mathrm{nm}$ ferroelectric dot inside a $0.50\ \mathrm{THz}$ $\mathrm{Si/Ge}$ phononic-bandgap defect mode ($12\ \mathrm{mV}$ steering bias, $3,403\times$ lower electrical $C V^2$, Landauer-consistent).
* **Vector 88 (Cytoplasmic Cage Unjamming):** Shows $10\ \mathrm{kHz}$ oscillatory shear ($\gamma_0 = 10^{-2}$) delivers $2.33\,k_B T$ to $\ge 1.0\ \mu\mathrm{m}$ organelle/aggregate cages with negligible heating ($\dot{q} = 0.63\ \mathrm{W/m^3}$), while explicitly bounding $10\ \mathrm{nm}$ single enzymes as unaffected ($2.3 \times 10^{-4}\,k_B T$).

---

## 5. Negative Results and Falsification Archive

Per `RESEARCH_PROTOCOL.md` Phase 5, two mechanisms investigated during this cycle were killed by first-principles arithmetic and are preserved here:

1. **Vector 84 (Dead): Kelvin-Meniscus Nanoporous Isotope Fractionator** ([84-kelvin-meniscus-isotope-fractionator-dead.md](file:///Users/arunkumar/Downloads/inf-research/directions/84-kelvin-meniscus-isotope-fractionator-dead.md))
   * *Hypothesis:* Confining $\mathrm{H_2O}/\mathrm{D_2O}$ in $r = 1.5\ \mathrm{nm}$ pores amplifies surface-tension/molar-volume differences via the Kelvin equation to drive room-temperature heavy-water enrichment.
   * *Killing Blow:* At $298.15\ \mathrm{K}$, $\Delta(\gamma V_m) = +2.5 \times 10^{-9}\ \mathrm{J\cdot m/mol}$ yields $\alpha_{\text{Kelvin}} = \exp(0.00134) = 1.00134$ ($0.134\%$ shift), which is **$117\times$ weaker** than ordinary bulk $298\ \mathrm{K}$ evaporation ($\alpha_{\text{bulk}} = 1.157$, $15.7\%$).

2. **Killed Mid-Check: Capillary-Resonant LLPS Condensate Unjamming**
   * *Hypothesis:* Pump the quadrupole shape mode ($f_2 \approx 124\ \mathrm{kHz}$) of $500\ \mathrm{nm}$ biological liquid-liquid phase-separated condensates to prevent solid fibril aging.
   * *Killing Blow:* Because condensate interfacial tension is ultra-low ($\gamma \approx 10^{-5}\ \mathrm{N/m}$), the hydrodynamic quality factor $Q = \sqrt{\gamma \rho r} / \eta \approx 0.07 \ll 1$. The mode is completely overdamped and exhibits no resonant amplification.

---

## 6. Discussion and Next Steps

Spatially selective material-state engineering provides a concrete, falsifiable alternative to bulk material redesign, provided two failure modes are controlled: (a) parasitic coupling between the local signal and unwanted degrees of freedom (such as normal $E_y$ platelet bridging in Vector 90 or anharmonic Umklapp leakage in Vector 87), and (b) rapid relaxation of the perturbed boundary back into the bulk state.

**Immediate Roadmap:**
1. Execute a 10,000-trial parameter sweep (`EXP-20261130-014`) on Vector 90's two-zone Poiseuille and DEP-torque equations to map the non-chaining operating window ($\Lambda$, $\phi$, $V_{\text{rms}}$, $f$).
2. Fabricate the $500\ \mu\mathrm{m}$ glass/ITO transparent test channel and run $\mu$-PIV + $\Delta P$ falsification.
3. Formalize Candidate B (Negative-Gaussian-Curvature $K_G < 0$ transition-state catalysis) if Vector 90 survives laboratory testing.

---

## 7. Primary Artifacts

* [83-snap-retracting-vacuum-thermal-firewall.md](file:///Users/arunkumar/Downloads/inf-research/directions/83-snap-retracting-vacuum-thermal-firewall.md) and [EXP-20261130-013](file:///Users/arunkumar/Downloads/inf-research/hypotheses/EXP-20261130-013-snap-retracting-thermal-firewall.md)
* [84-kelvin-meniscus-isotope-fractionator-dead.md](file:///Users/arunkumar/Downloads/inf-research/directions/84-kelvin-meniscus-isotope-fractionator-dead.md)
* [85-interfacial-dipole-evaporation-anomaly.md](file:///Users/arunkumar/Downloads/inf-research/directions/85-interfacial-dipole-evaporation-anomaly.md)
* [86-strain-curvature-flexo-thermal-coupling.md](file:///Users/arunkumar/Downloads/inf-research/directions/86-strain-curvature-flexo-thermal-coupling.md)
* [87-band-filtered-stochastic-resonance-logic.md](file:///Users/arunkumar/Downloads/inf-research/directions/87-band-filtered-stochastic-resonance-logic.md)
* [88-non-thermal-cytoplasm-unjamming.md](file:///Users/arunkumar/Downloads/inf-research/directions/88-non-thermal-cytoplasm-unjamming.md)
* [89-reversible-noise-assisted-ion-channel-computing.md](file:///Users/arunkumar/Downloads/inf-research/directions/89-reversible-noise-assisted-ion-channel-computing.md)
* [90-wall-localized-plug-flow-inversion.md](file:///Users/arunkumar/Downloads/inf-research/directions/90-wall-localized-plug-flow-inversion.md)
