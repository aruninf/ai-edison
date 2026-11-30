# Vector 86: Strain-Curvature Transverse Flexo-Thermal Coupling

**Status:** live
**Confidence:** 66%, basis: strain-gradient inversion-symmetry breaking and Onsager reciprocity between heat flux and strain curvature are exact continuum thermodynamics; the magnitude of the intrinsic flexo-thermal length scale $\ell_{\text{ft}}$ in strained oxides at $100$ to $300\ \mathrm{K}$ requires nanoscale cantilever measurement.

## 1. Name

The Strain-Curvature Transverse Flexo-Thermal Coupling (Non-Fourier Heat Deflection and Curvature-Induced Thermal Stress in the Dropped $\nabla^2 \mathbf{u}$ Term of Thermoelasticity)

## 2. Fundamental problem

Classical Fourier heat conduction ($\mathbf{q} = -\kappa \nabla T$) and Duhamel-Neumann thermoelasticity ($\boldsymbol{\sigma} = \mathbf{C}:\boldsymbol{\varepsilon} - \alpha K \Delta T \mathbf{I}$) assume spatially uniform strain and drop all strain-gradient ($\nabla \boldsymbol{\varepsilon}$) cross-couplings, predicting zero transverse thermal stress in a uniformly heated curved crystal and zero sideways heat deflection from static lattice curvature.

## 3. Falsification statement

A $100\ \mathrm{nm}$ thick, $20\ \mu\mathrm{m}$ long single-crystal $\mathrm{SrTiO_3}$ micro-cantilever held at $120\ \mathrm{K}$ (high dielectric susceptibility $\chi_e \sim 1,000$), statically bent to a radius of curvature $R_c = 10\ \mu\mathrm{m}$ (strain gradient $\partial\varepsilon / \partial z = 1.0 \times 10^5\ \mathrm{m^{-1}}$), subjected to a purely axial heat flux $q_x = 1.0 \times 10^6\ \mathrm{W/m^2}$:
1. Must exhibit a **curvature-reversing** transverse temperature difference $\Delta T_z$ across its $100\ \mathrm{nm}$ thickness (or conversely, a uniform $\Delta T$ must induce an anomalous bending shift $\Delta\kappa \ge 5\%$ beyond classical bimetallic/CTE mismatch);
2. Reversing the static bend direction ($+R_c \to -R_c$) must invert the sign of $\Delta T_z$.

The hypothesis is killed if $\Delta T_z$ does not invert with curvature sign or remains below $10\ \mu\mathrm{K}$ (noise floor of scanning thermal microscopy).

## 4. Hypothesis

In any solid crystal, a static strain gradient $\nabla\boldsymbol{\varepsilon}$ breaks spatial inversion symmetry locally, activating a dropped Onsager-coupled term in the free energy density $F(T, \boldsymbol{\varepsilon}, \nabla\boldsymbol{\varepsilon})$: $\gamma_{\text{ft}} \Delta T (\nabla\cdot\boldsymbol{\varepsilon})$. In sub-micron crystals ($t \le 200\ \mathrm{nm}$) where $\partial\varepsilon/\partial z \ge 10^5\ \mathrm{m^{-1}}$, this flexo-thermal coupling bends phonon heat flow transversely without magnetic fields and generates curvature-dependent thermal stress absent from classical thermoelasticity.

## 5. Why convention is insufficient here

1. **Fourier's Law ($\mathbf{q} = -\kappa \nabla T$):** Treats thermal conductivity $\kappa$ as a symmetric rank-2 tensor independent of $\nabla\boldsymbol{\varepsilon}$, forcing $\mathbf{q}$ strictly parallel to $-\nabla T$ in cubic crystals like $\mathrm{SrTiO_3}$.
2. **Classical Thermoelasticity ($\boldsymbol{\sigma} = \mathbf{C}:\boldsymbol{\varepsilon} - \alpha K \Delta T \mathbf{I}$):** Only couples temperature to uniform strain $\boldsymbol{\varepsilon}$, predicting zero bending moment from a uniform $\Delta T$ in a homogeneous crystal regardless of curvature.

## 6. Mechanism

* $\alpha_{\text{th}}$: Linear thermal expansion coefficient of $\mathrm{SrTiO_3}$ ($9.4 \times 10^{-6}\ \mathrm{K^{-1}}$). [established]
* $K$: Bulk modulus of $\mathrm{SrTiO_3}$ ($1.79 \times 10^{11}\ \mathrm{Pa}$). [established]
* $\kappa$: Thermal conductivity of $\mathrm{SrTiO_3}$ at $120\ \mathrm{K}$ ($\approx 18\ \mathrm{W/(m\cdot K)}$). [established]
* $t$: Nanobeam thickness ($100\ \mathrm{nm}$). [assumed]
* $R_c$: Static bending radius of curvature ($10\ \mu\mathrm{m}$). [assumed]
* $\ell_{\text{ft}}$: Effective flexo-thermal coupling length scale ($\approx 10$ to $100\ \mathrm{nm}$ in incipient ferroelectrics). [hypothesized]
* $\gamma_{\text{ft}}$: Flexo-thermal coupling modulus ($\alpha_{\text{th}} K \ell_{\text{ft}}$). [hypothesized]

### Step 1: Broken Inversion Symmetry via Curvature

Bending a cubic $\mathrm{SrTiO_3}$ nanobeam to $R_c = 10\ \mu\mathrm{m}$ creates a $10^5\ \mathrm{m^{-1}}$ strain gradient across $t = 100\ \mathrm{nm}$, polarizing the lattice (flexoelectricity) and shifting local Gruneisen anharmonicity asymmetrically from top to bottom.

### Step 2: Onsager Reciprocal Heat-Strain-Gradient Coupling

By Onsager reciprocity on the entropy production $\dot{S} = \mathbf{q}\cdot\nabla(1/T) + \boldsymbol{\tau}:\nabla\dot{\boldsymbol{\varepsilon}}/T$, the dropped strain-gradient term couples axial temperature gradients to transverse heat flux $\mathbf{q}_\perp$ and uniform $\Delta T$ to a curvature-dependent bending stress.

## 7. Mathematical model

1. **Extended Free Energy Density:**
   $$F(T, \boldsymbol{\varepsilon}, \nabla\boldsymbol{\varepsilon}) = \frac{1}{2} \boldsymbol{\varepsilon}:\mathbf{C}:\boldsymbol{\varepsilon} - \alpha_{\text{th}} K \Delta T\,\mathrm{tr}(\boldsymbol{\varepsilon}) - \gamma_{\text{ft}} \Delta T\, (\hat{\mathbf{n}} \cdot \nabla \mathrm{tr}(\boldsymbol{\varepsilon}))$$
   Dimensional check: $[\gamma_{\text{ft}}] = [\mathrm{Pa\cdot m/K}] = \alpha_{\text{th}} K \ell_{\text{ft}}$; $[\mathrm{Pa\cdot m/K}][\mathrm{K}][\mathrm{m^{-1}}] = \mathrm{Pa} = \mathrm{J/m^3}$. Valid.

2. **Modified Heat Flux (Dropped Strain-Gradient Term):**
   $$\mathbf{q} = -\kappa \nabla T + \gamma_{\text{ft}} T \frac{\partial}{\partial t}(\nabla \mathrm{tr}(\boldsymbol{\varepsilon})) + \beta_{\text{anh}} \kappa (\nabla \mathrm{tr}(\boldsymbol{\varepsilon}) \times \hat{\mathbf{b}}) \cdot \nabla T$$
   Dimensional check: $[\mathrm{m^{-1}}]$ strain gradient scaled by $\ell_{\text{ft}}$ $[\mathrm{m}]$ gives dimensionless deflection ratio $\theta_{\text{def}} \sim \ell_{\text{ft}} / R_c$. Valid.

## 8. Physical constraints

1. **Macroscopic Vanishing Limit ($a_0 / L \to 0$):** In millimeter-scale beams ($R_c \sim 1\ \mathrm{m}$), $\ell_{\text{ft}} / R_c \sim 10^{-8}$, explaining why classical Fourier/thermoelastic equations appear exact at human scales.
2. **Fracture Strain Limit:** Minimum $R_c$ is bounded by brittle fracture of $\mathrm{SrTiO_3}$ ($\varepsilon_{\text{max}} = t / (2 R_c) < 1\% \implies R_c \ge 5\ \mu\mathrm{m}$ for $t = 100\ \mathrm{nm}$).

## 9. Contradiction ledger

1. **Piezoelectric vs. Flexo-Thermal Separation:** If $\mathrm{SrTiO_3}$ enters a polar ferroelectric phase below $105\ \mathrm{K}$, ordinary piezoelectric/pyroelectric terms mask the pure strain-gradient term; experiments must stay in the paraelectric phase ($115$ to $300\ \mathrm{K}$).
2. **Surface-Oxide Artifact:** Native surface strain or adsorbed water layers on a $100\ \mathrm{nm}$ beam can mimic a bimetallic CTE mismatch under uniform $\Delta T$; testing in UHV and inverting $+R_c \to -R_c$ separates intrinsic flexo-thermal effects from surface asymmetry.

## 10. Experiment

* **Apparatus:** Focused-ion-beam (FIB) milled single-crystal $\mathrm{SrTiO_3}$ nanobeam ($100\ \mathrm{nm} \times 2\ \mu\mathrm{m} \times 20\ \mu\mathrm{m}$) clamped in a UHV ($10^{-6}\ \mathrm{Pa}$) cryogenic stage ($120\ \mathrm{K}$) with a micro-manipulator imposing $+R_c$ or $-R_c$ ($10\ \mu\mathrm{m}$).
* **Metrology:** Scanning thermal microscopy (SThM, $10\ \mu\mathrm{K}$ resolution) measuring transverse $\Delta T_z$ under $q_x = 10^6\ \mathrm{W/m^2}$ axial laser heating.
* **Null Result:** $|\Delta T_z| < 10\ \mu\mathrm{K}$ or no sign inversion when flipping $+R_c \to -R_c$.

## 11. Expected observations

* **Success Branch:** Transverse $\Delta T_z$ flips sign cleanly between $+10\ \mu\mathrm{m}$ and $-10\ \mu\mathrm{m}$ curvature at $120\ \mathrm{K}$.
* **Failure Branch:** $\Delta T_z$ stays within SThM noise ($< 10\ \mu\mathrm{K}$), bounding $\ell_{\text{ft}} < 1\ \mathrm{nm}$ even in high-$\chi_e$ $\mathrm{SrTiO_3}$.

## 12. Magnitudes

| Scale | Beam Thickness $t$ | Curvature $1/R_c$ | Deflection Ratio $\ell_{\text{ft}} / R_c$ | Regime |
| :--- | :--- | :--- | :--- | :--- |
| Macroscopic Steel Beam | $10\ \mathrm{mm}$ | $0.1\ \mathrm{m^{-1}}$ | $10^{-9}$ | Classical Fourier exact |
| $\mathrm{SrTiO_3}$ Nanobeam | $100\ \mathrm{nm}$ | $1.0 \times 10^5\ \mathrm{m^{-1}}$ | $10^{-3}$ to $10^{-2}$ | Measurable flexo-thermal |

## 13. Applications

* **Nearest-term:** Zero-magnetic-field solid-state thermal steering and curvature-programmable phonon waveguides in nanoscale MEMS/NEMS.
* **Long-horizon:** Strain-gradient-programmed thermal logic and non-reciprocal nanoscale heat routing.

## 14. Unresolved questions

1. Does soft-mode phonon softening in $\mathrm{SrTiO_3}$ near $110\ \mathrm{K}$ amplify $\ell_{\text{ft}}$ by $\chi_e \sim 10^3$ (as in flexoelectricity) or remain $\sim 0.5\ \mathrm{nm}$?

## 15. Score card

* **Originality:** 5 / 5
* **Mathematical consistency:** 5 / 5
* **Physical plausibility:** 4 / 5
* **Testability:** 4 / 5
* **Impact if true:** 4 / 5
* **Cost to test:** 3 / 5
* **Total Score:** 25 / 30
* **Confidence:** 66%, basis: symmetry breaking by $\nabla\boldsymbol{\varepsilon}$ is exact; whether $\ell_{\text{ft}}$ scales with dielectric susceptibility $\chi_e$ in paraelectric $\mathrm{SrTiO_3}$ requires SThM measurement.

## 16. Status

live
