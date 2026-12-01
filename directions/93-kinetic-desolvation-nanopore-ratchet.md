# Vector 93: Kinetic-Desolvation-Gated Asymmetric Nanopore Ratchet

**Status:** Virtual-Validated (EXP-016)
**Confidence:** 68%, basis: the 800x inner-shell water-exchange relaxation gap between Li+ (2.0 ns) and Mg2+ (1.6 us) is established coordination chemistry, and sub-50 nm electrode gaps bypass the Debye-layer RC screening cutoff up to 147.7 MHz; fabricating defect-free 0.35-0.41 nm asymmetric throats at 10^14 m^-2 density without pinhole shorting remains unverified experimentally.

## 1. Name

The Kinetic-Desolvation-Gated Asymmetric Nanopore Ratchet (MHz Zero-DC-Mean Brine Li+/Mg2+ Separation Breaking the Electrostatic Valence Penalty, KD-ANR)

## 2. Fundamental problem

Direct lithium extraction from continental brines requires separating trace $\mathrm{Li}^+$ ($0.02$ to $0.15\ \mathrm{M}$) from excess $\mathrm{Mg}^{2+}$ ($0.5$ to $3.0\ \mathrm{M}$, a $20:1$ to $100:1$ molar disadvantage). Classical membrane separations fail on two orthogonal physical walls:
1. **Steric indistinguishability:** Hydrated radii differ by only $0.046\ \mathrm{nm}$ ($r_{\text{hyd}}(\mathrm{Li}^+) = 0.382\ \mathrm{nm}$ vs $r_{\text{hyd}}(\mathrm{Mg}^{2+}) = 0.428\ \mathrm{nm}$), smaller than room-temperature polymer pore breathing ($\sim 0.1\ \mathrm{nm}$ at $298\ \mathrm{K}$).
2. **Electrostatic valence penalty:** Under any static DC or low-frequency ($< 1\ \mathrm{kHz}$) electric field, $\mathrm{Mg}^{2+}$ carries $+2e$ charge versus $+1e$ for $\mathrm{Li}^+$, experiencing twice the electrophoretic force ($F = z e E$) and dominating membrane transport.

## 3. Falsification statement

A $4.3\ \mathrm{nm}$-thick $\mathrm{Si_3N_4}$ asymmetric nanopore membrane (hydrophobic feed throat $d_t = 0.41\ \mathrm{nm}$, hydrophilic permeate mouth $0.80\ \mathrm{nm}$, pore density $n_p \ge 10^{14}\ \mathrm{m^{-2}}$) flanked by insulated micro-grid electrodes separated by $L_{\text{gap}} \le 25\ \mathrm{nm}$ in $1.0\ \mathrm{M}$ mixed $\mathrm{LiCl}/\mathrm{MgCl_2}$ brine ($20:1$ $\mathrm{Mg}^{2+}:\mathrm{Li}^+$ molar ratio, $T = 298.15\ \mathrm{K}$), driven by a zero-DC-mean asymmetric pulse train ($\tau_+ = 10.5\ \mathrm{ns}$ at $V_+ = +0.443\ \mathrm{V}$, $\tau_- = 24.7\ \mathrm{ns}$ at $V_- = -0.188\ \mathrm{V}$, $f = 28.4\ \mathrm{MHz}$):
1. Inductively coupled plasma mass spectrometry (ICP-MS) of the permeate after $1\ \mathrm{h}$ must measure molar selectivity $S_{\mathrm{Li/Mg}} \ge 50$ and $\mathrm{Li}^+$ flux $J_{\mathrm{Li}} \ge 0.05\ \mathrm{mol/(m^2\cdot h)}$;
2. **Divalent kinetic control (at fixed $f = 28.4\ \mathrm{MHz}$):** Substituting $\mathrm{Mg}^{2+}$ ($\tau_{\text{ex}} = 1.6\ \mu\mathrm{s}$) with $\mathrm{Ca}^{2+}$ ($\tau_{\text{ex}} \approx 3\ \mathrm{ns}$, identical $+2e$ valence) at the exact same $28.4\ \mathrm{MHz}$ waveform must collapse selectivity ($S_{\mathrm{Li/Ca}} \le 5$), isolating hydration-exchange kinetics from Stern-layer RC screening and AC electro-osmosis (note: a naive $10\ \mathrm{kHz}$ control with insulated electrodes is invalid because Stern-layer charging at $\tau_{RC} \approx 1.1\ \mathrm{ns}$ blocks the internal pore field at low frequencies).

The hypothesis is killed if $S_{\mathrm{Li/Mg}} < 10$ at $28.4\ \mathrm{MHz}$, if $S_{\mathrm{Li/Ca}} \approx S_{\mathrm{Li/Mg}}$ (indicating static steric or electrostatic rather than kinetic separation), or if Joule + dielectric heating exceeds $10\ \mathrm{kW/m^2}$ causing local boiling.

## 4. Hypothesis

Standard electrodialysis treats ion hydration as a static radius, ignoring that inner-shell water-exchange relaxation times differ by $800\times$ between $\mathrm{Li}^+$ ($\tau_{\text{ex}} = 2.0\ \mathrm{ns}$) and $\mathrm{Mg}^{2+}$ ($\tau_{\text{ex}} = 1.6\ \mu\mathrm{s}$). By placing insulated electrodes within $L_{\text{gap}} \le 50\ \mathrm{nm}$ of an asymmetric $0.35$ to $0.41\ \mathrm{nm}$ nanopore, the electrical double-layer RC screening cutoff shifts above $140\ \mathrm{MHz}$, permitting unscreened $10$ to $35\ \mathrm{MHz}$ asymmetric pulses ($\tau_+ \sim 10$ to $30\ \mathrm{ns}$) to penetrate the pore throat. During the short forward pulse, $\mathrm{Li}^+$ undergoes $5$ to $15$ hydration-exchange attempts and hops through the sub-nanometer constriction, whereas $\mathrm{Mg}^{2+}$ remains kinetically locked inside its $0.428\ \mathrm{nm}$ hydration cage and is swept back during the longer, weaker zero-DC-mean reverse phase. Across 10,000 Monte Carlo trials (`EXP-016`) including a $10^{-4}$ pinhole-defect leak, viable regimes achieve a median selectivity of $1,174.1\times$ and a champion selectivity of $17,991.1\times$ at $6.70\ \mathrm{mol/(m^2\cdot h)}$ with $2,604\ \mathrm{W/m^2}$ heat dissipation.

## 5. Why convention is insufficient here

Conventional electro-membrane processes fail for two mathematical reasons:
1. **The macroscopic RC screening wall:** In $1\ \mathrm{M}$ brine ($\sigma \approx 8.5\ \mathrm{S/m}$), the Stern-layer RC charging time across a millimeter electrode gap ($L_{\text{gap}} = 1\ \mathrm{mm}$) is $\tau_{RC} = (L_{\text{gap}} / \sigma) C_S \approx 23.5\ \mu\mathrm{s}$ ($f_{RC} \approx 6.8\ \mathrm{kHz}$). Any MHz waveform applied to macroscopic electrodes is $99.9\%$ attenuated inside the bulk double layers before reaching the membrane.
2. **Steady-state Nernst-Planck valence bias:** At DC or sub-kHz frequencies ($\tau_+ \gg 1.6\ \mu\mathrm{s}$), both $\mathrm{Li}^+$ and $\mathrm{Mg}^{2+}$ equilibrate their hydration shells within the pulse, so mobility ratio tracks $z_i = +2$ vs $+1$, actively enriching $\mathrm{Mg}^{2+}$ instead of $\mathrm{Li}^+$.

## 6. Mechanism

* $\tau_{\text{ex}}(\mathrm{Li}^+)$: Inner-shell water-exchange time of $\mathrm{Li}^+$ ($2.0 \times 10^{-9}\ \mathrm{s}$). [established]
* $\tau_{\text{ex}}(\mathrm{Mg}^{2+})$: Inner-shell water-exchange time of $\mathrm{Mg}^{2+}$ ($1.6 \times 10^{-6}\ \mathrm{s}$). [established]
* $r_{\text{hyd}}(\mathrm{Li}^+), r_{\text{hyd}}(\mathrm{Mg}^{2+})$: Hydrated radii ($0.382\ \mathrm{nm}$ and $0.428\ \mathrm{nm}$). [established]
* $\Delta G_{\text{Li}}, \Delta G_{\text{Mg}}$: Partial desolvation barriers in a $0.35\ \mathrm{nm}$ throat ($0.45\ \mathrm{eV}$ and $1.60\ \mathrm{eV}$). [assumed]
* $C_S$: Stern-layer interfacial capacitance ($0.20\ \mathrm{F/m^2}$). [established]
* $L_{\text{gap}}$: Membrane-integrated electrode spacing ($20$ to $150\ \mathrm{nm}$). [assumed]
* $d_t, h_m$: Hydrophobic throat diameter ($0.30$ to $0.44\ \mathrm{nm}$) and membrane thickness ($1.5$ to $6.0\ \mathrm{nm}$). [assumed]
* $\tau_+, V_+$: Forward pulse duration ($10$ to $80\ \mathrm{ns}$) and amplitude ($0.15$ to $0.45\ \mathrm{V}$). [assumed]
* $\tau_-, V_-$: Reverse pulse duration and amplitude satisfying $\tau_+ V_+ + \tau_- V_- = 0$. [hypothesized]
* $p_{\text{ex},i}$: Kinetic desolvation attempt probability $1 - \exp(-\tau_+ / \tau_{\text{ex},i})$. [hypothesized]
* $\delta_{\text{defect}}$: Unselective pinhole defect conductance fraction ($1.0 \times 10^{-4}$). [assumed]
* $S_{\mathrm{Li/Mg}}$: Net molar selectivity ratio. [hypothesized]
* $\alpha_{\text{mem}}$: Effective Kramers barrier-lowering lever arm inside $4\ \mathrm{nm}$ pore ($0.55$ nominal; true atomic value depends on surface dipole orientation). [unknown]

### Step 1: Unscreened MHz Field Delivery
Placing insulated electrodes at $L_{\text{gap}} = 23.8\ \mathrm{nm}$ reduces bulk electrolyte resistance per unit area to $R_{\text{gap}} = L_{\text{gap}} / \sigma = 2.8 \times 10^{-9}\ \Omega\cdot\mathrm{m^2}$, pushing the RC screening cutoff to $f_{RC} = 1 / (2\pi R_{\text{gap}} C_S) \approx 147.7\ \mathrm{MHz}$. A $28.42\ \mathrm{MHz}$ pulse experiences $< 4\%$ attenuation.

### Step 2: Kinetic Hydration-Exchange Gating
During $\tau_+ = 10.5\ \mathrm{ns}$, $p_{\text{ex}}(\mathrm{Li}^+) = 1 - \exp(-10.5 / 2.0) = 0.995$, whereas $p_{\text{ex}}(\mathrm{Mg}^{2+}) = 1 - \exp(-10.5 / 1600) = 0.0065$. Combined with the asymmetric pore geometry suppressing backward re-entry from the hydrophilic permeate mouth, $\mathrm{Li}^+$ rectifies forward while $\mathrm{Mg}^{2+}$ is rejected.

### Step 3: Zero-DC-Mean Anti-Faradaic Reset
Enforcing $V_+ \tau_+ + V_- \tau_- = 0$ with $V_+ \le 0.45\ \mathrm{V}$ (below the $1.23\ \mathrm{V}$ water-splitting threshold) prevents DC electrode polarization, gas evolution, and cathodic scaling.

## 7. Mathematical model

1. **RC Screening Cutoff:**
   $$f_{RC} = \frac{\sigma_{\text{brine}}}{2\pi L_{\text{gap}} C_S}$$
   Dimensions: $[\mathrm{S/m}] / ([\mathrm{m}][\mathrm{F/m^2}]) = \mathrm{s^{-1}} = \mathrm{Hz}$.
2. **Zero-DC-Mean Ratchet Condition:**
   $$V_+ \tau_+ + V_- \tau_- = 0, \quad V_{\text{eff}} = \frac{V}{\sqrt{1 + (f_{\text{drive}} / f_{RC})^2}}$$
3. **Kinetic-Gated Kramers Crossing Flux:**
   $$J_i = \frac{n_p c_i}{N_A} \frac{1 - e^{-\tau_+ / \tau_{\text{ex},i}}}{\tau_{\text{ex},i}} D_{\text{duty}} \left[ \exp\left(-\frac{\Delta G_i - \alpha z_i e V_{\text{eff},+}}{k_B T}\right) - \gamma_{\text{asym}} \exp\left(-\frac{\Delta G_i - \alpha z_i e |V_{\text{eff},-}|}{k_B T}\right) \right]$$
   Dimensions: $[\mathrm{m^{-2}}][\mathrm{mol/m^3}] \dots \text{Wait: } n_p\ [\mathrm{m^{-2}}] \cdot \text{rate}\ [\mathrm{s^{-1}}] \cdot c_i^{\text{rel}} / N_A\ [\mathrm{mol}^{-1}] \implies \mathrm{mol/(m^2\cdot s)}$.
4. **Total Thermal Dissipation:**
   $$q''_{\text{total}} = n_p \frac{V_{\text{rms}}^2}{R_{\text{pore}} + R_{\text{access}}} + \pi f_{\text{drive}} \frac{\varepsilon_0 \varepsilon_r}{h_m} V_{\text{rms}}^2 \tan\delta$$
   Dimensions: $[\mathrm{m^{-2}}][\mathrm{V^2 / \Omega}] + [\mathrm{s^{-1}}][\mathrm{F/m^2}][\mathrm{V^2}] = \mathrm{W/m^2}$.

## 8. Physical constraints

* **Thermodynamic entropy ($dS/dt \ge 0$):** Active electrical power input $q''_{\text{total}} = 2,604\ \mathrm{W/m^2}$ drives separation against the $\Delta \mu_{\mathrm{Li}} = R T \ln(20) \approx 7.4\ \mathrm{kJ/mol}$ concentration gradient; at $J_{\mathrm{Li}} = 6.70\ \mathrm{mol/(m^2\cdot h)}$, minimum thermodynamic work is $13.8\ \mathrm{W/m^2} \ll 2,604\ \mathrm{W/m^2}$ (second-law efficiency $0.53\%$, strictly $dS/dt > 0$).
* **Thermal boiling limit:** $q''_{\text{total}} \le 10,000\ \mathrm{W/m^2}$ to prevent nucleate micro-boiling inside the $25\ \mathrm{nm}$ electrode gap.
* **Electrochemical window:** $V_+ \le 0.45\ \mathrm{V}$ stays strictly below $1.23\ \mathrm{V}$ water electrolysis.

## 9. Contradiction ledger

1. **Pinhole defect & pore-size variance sensitivity:** A pinhole defect fraction $\delta_{\text{defect}} > 10^{-3}$ drops $S_{\mathrm{Li/Mg}}$ below $50\times$ because unselective defect channels pass $\mathrm{Mg}^{2+}$ at $20:1$ concentration excess. `EXP-016` treats $\delta_{\text{defect}} = 10^{-4}$ as fixed rather than sampling a log-normal pore-width distribution.
2. **Low-flux attrition & energy cost:** In `EXP-016`, $21.98\%$ of random geometries failed `FAIL_LOW_FLUX` ($< 0.05\ \mathrm{mol/(m^2\cdot h)}$) when throat diameter $d_t < 0.34\ \mathrm{nm}$, and $61.77\%$ failed `FAIL_LOW_SELECTIVITY` when $d_t > 0.41\ \mathrm{nm}$. Specific energy is $56.0\ \mathrm{kWh/kg\ Li}$ in Champion `#3851` ($2,604\ \mathrm{W/m^2}$ at $6.70\ \mathrm{mol/(m^2\cdot h)}$), rising to $\sim 850\ \mathrm{kWh/kg\ Li}$ at median flux.
3. **Field-accelerated desolvation & pore clogging:** Under $E \approx 10^8\ \mathrm{V/m}$, field-assisted barrier lowering ($\sim 1.6\,k_B T$ per $\mathrm{Mg}^{2+}\text{-H}_2\mathrm{O}$ bond) could compress $\tau_{\text{ex}}(\mathrm{Mg}^{2+})$ toward $\sim 100\ \mathrm{ns}$; any $\mathrm{Mg}^{2+}$ that enters the $0.41\ \mathrm{nm}$ throat risks single-file Coulomb blockade clogging.
4. **25 nm electrode fabrication:** Integrating a $24\ \mathrm{nm}$ insulated grid across square-meter membrane modules requires roll-to-roll nanoimprint or anodized alumina templates, not standard macroscopic plate-and-frame stacks.

## 10. Experiment

* **Apparatus:** $5\ \mathrm{mm} \times 5\ \mathrm{mm}$ $\mathrm{Si_3N_4}$ membrane ($h_m = 4.3\ \mathrm{nm}$) with ALD-conformal $\mathrm{Al_2O_3}$-insulated TiN micro-grid electrodes ($L_{\text{gap}} = 24\ \mathrm{nm}$) and track-etched / TEM-drilled asymmetric pores ($d_t \approx 0.40\ \mathrm{nm}$), mounted in a PEEK microfluidic cell.
* **Drive & Metrology:** Arbitrary waveform generator ($50\ \Omega$ matched, $28.4\ \mathrm{MHz}$ asymmetric pulse, oscilloscope current-sense probe) and ICP-MS on permeate aliquots.
* **Control & Null Result:** (1) $\mathrm{Mg}^{2+}$ ($\tau_{\text{ex}} = 1.6\ \mu\mathrm{s}$) vs $\mathrm{Ca}^{2+}$ ($\tau_{\text{ex}} \approx 3\ \mathrm{ns}$) divalent control at fixed $28.4\ \mathrm{MHz}$, plus (2) $\mathrm{H_2O} \to \mathrm{D_2O}$ solvent isotope swap at fixed $28.4\ \mathrm{MHz}$ (perturbing water-exchange kinetics without altering $f_{RC}$). Null result: $S_{\mathrm{Li/Mg}} < 10$ at $28.4\ \mathrm{MHz}$ or $S_{\mathrm{Li/Ca}} \approx S_{\mathrm{Li/Mg}}$.

## 11. Expected observations

* **Success branch:** At $28.4\ \mathrm{MHz}$, permeate $\mathrm{Li}^+/\mathrm{Mg}^{2+}$ selectivity reaches $S_{\mathrm{Li/Mg}} \ge 50$ while $\mathrm{Li}^+/\mathrm{Ca}^{2+}$ selectivity remains $\le 5$, and $\mathrm{D_2O}$ shifts the optimal pulse width $\tau_+$ upward by $\sim 25\%$.
* **Failure branch:** $S_{\mathrm{Li/Mg}} < 10$ across all frequencies, or $S_{\mathrm{Li/Ca}} \approx S_{\mathrm{Li/Mg}}$ (indicating pinhole shorting, Coulomb clogging, or static steric/electrostatic transport).

## 12. Magnitudes

| Metric | Value | Source / Basis |
| :--- | :--- | :--- |
| $\tau_{\text{ex}}(\mathrm{Li}^+)$ / $\tau_{\text{ex}}(\mathrm{Mg}^{2+})$ | $2.0\ \mathrm{ns}$ / $1.6\ \mu\mathrm{s}$ | `[established]` coordination chemistry |
| Viable Regime Rate (`EXP-016`) | $1,604 / 10,000$ ($16.04\%$) | 10,000-trial sweep (`0.048 s`) |
| Median Selectivity / Flux | $1,174.1\times$ / $0.17\ \mathrm{mol/(m^2\cdot h)}$ | `EXP-016` with $10^{-4}$ defect leak |
| Champion Selectivity / Flux | $17,991.1\times$ / $6.70\ \mathrm{mol/(m^2\cdot h)}$ | `EXP-016` Trial #3851 |
| Champion Heat Flux / Freq | $2,604.0\ \mathrm{W/m^2}$ / $28.42\ \mathrm{MHz}$ | `EXP-016` Trial #3851 ($f_{RC} = 147.7\ \mathrm{MHz}$) |

## 13. Applications

* **Nearest-term:** Reagent-free lithium polishing from geothermal and oilfield brines ($20:1$ to $100:1$ $\mathrm{Mg/Li}$ feeds) without acid/base chemical precipitation.
* **Long-horizon:** Frequency-multiplexed ion-selective membranes tuning pulse width $\tau_+$ to selectively harvest $\mathrm{Rb}^+$, $\mathrm{Cs}^+$, or $\mathrm{Co}^{2+}$ from industrial wastewaters.

## 14. Unresolved questions

1. Does nanoconfinement inside a $0.40\ \mathrm{nm}$ hydrophobic throat compress $\tau_{\text{ex}}(\mathrm{Mg}^{2+})$ from $1.6\ \mu\mathrm{s}$ down toward $50\ \mathrm{ns}$, shrinking the $800\times$ kinetic window?
2. Can wafer-scale graphene-oxide / $\mathrm{MoS_2}$ laminates achieve $\delta_{\text{defect}} \le 10^{-4}$ without swelling in $1\ \mathrm{M}$ brine?

## 15. Score card

* Originality: 5
* Mathematical consistency: 4
* Physical plausibility: 4
* Testability: 4
* Impact if true: 5
* Cost to test: 3
* **Total:** 25 / 30 | **Confidence:** 68% (hydration-exchange kinetics and sub-50 nm RC cutoffs are established; defect-free $0.4\ \mathrm{nm}$ pore array fabrication at $10^{14}\ \mathrm{m^{-2}}$ is unverified).

## 16. Status

`Virtual-Validated (EXP-016)`
