# Vector 97: Steric-Excluded Current-Funneled Pinhole Self-Sealing

**Status:** Virtual-Validated (EXP-020)
**Confidence:** 72%, basis: steric exclusion of >1.3 nm dendrimer/PEG monomers from 0.40 nm pores and electropolymerization at locally elevated leak current density are established polymer-electrochemistry physics; avoiding slow surface-adsorption fouling on intact 0.40 nm pore mouths over hundreds of healing cycles remains unverified experimentally.

## 1. Name

Steric-Excluded Current-Funneled Pinhole Self-Sealing for Sub-Nanometer Separation Membranes (SE-CFPS)

## 2. Fundamental problem

Sub-nanometer separation membranes ($d_{\text{pore}} = 0.40\ \mathrm{nm}$, such as graphene-oxide, $\mathrm{MoS_2}$, and Vector 93's KD-ANR) fail in industrial scale-up because a tiny pinhole defect area fraction ($0.03\%$ to $0.5\%$ of $5$ to $40\ \mathrm{nm}$ pinholes) conducts $100\times$ to $1,000\times$ more unselective leak flux than intact $0.40\ \mathrm{nm}$ pores, collapsing $\mathrm{Li}^+/\mathrm{Mg}^{2+}$ or gas selectivity from $> 1,000\times$ down to $< 15\times$. Conventional post-fabrication interfacial polymerization coats the *entire* membrane indiscriminately, clogging intact $0.40\ \mathrm{nm}$ pores and killing permeability.

## 3. Falsification statement

A $0.40\ \mathrm{nm}$ nanoporous $\mathrm{Si_3N_4}$/$\mathrm{MoS_2}$ membrane with $0.032\%$ pinhole defect area (mean defect diameter $8.6\ \mathrm{nm}$, baseline $\mathrm{Li}^+/\mathrm{Mg}^{2+}$ selectivity degraded to $\le 20\times$) exposed to a $1.40\ \mathrm{mM}$ aqueous feed of $1.34\ \mathrm{nm}$ bulky electropolymerizable monomer (e.g. sulfonated dendrimer-pyrrole) under a $1.0\ \mathrm{V}$ DC/pulsed healing bias for $197\ \mathrm{s}$, then rinsed and re-tested in monomer-free brine:
1. ICP-MS must confirm $\mathrm{Li}^+/\mathrm{Mg}^{2+}$ selectivity recovers by $\ge 10\times$ (target $\ge 250\times$, champion $680.4\times$) while retaining $\ge 80\%$ of original intact-pore $\mathrm{Li}^+$ permeation flux;
2. **Non-polymerizing size-control:** Repeating with a $1.34\ \mathrm{nm}$ inert (non-polymerizable) dendrimer must fail to sustain selectivity after rinsing ($< 2\times$ permanent gain), proving covalent electropolymeric plugging rather than transient physical clogging.

The hypothesis is killed if post-rinse selectivity stays $< 50\times$, or if intact-pore $\mathrm{Li}^+$ flux drops by $> 30\%$ due to surface monomer fouling.

## 4. Hypothesis

By choosing a soluble electropolymerizable monomer whose hydrodynamic diameter ($d_m = 1.34\ \mathrm{nm}$) is $> 3\times$ larger than the intact $0.40\ \mathrm{nm}$ pores yet smaller than lethal pinholes ($3$ to $40\ \mathrm{nm}$), the intact selective pores sterically reject the monomer ($0\%$ internal clogging). Meanwhile, ionic leak current funnels preferentially through the low-resistance pinholes, dragging monomers into the defects and polymerizing an insoluble plug *only* inside defects $> 1.34\ \mathrm{nm}$ until each defect chokes below $1.34\ \mathrm{nm}$ and self-terminates. Across 10,000 Monte Carlo trials (`EXP-020`), $27.23\%$ of configurations achieve $> 100\times$ post-seal selectivity, with a median of $262.3\times$ and Champion `#952` recovering selectivity from $15.51\times$ to $680.4\times$ ($43.9\times$ gain) at $96.2\%$ flux retention.

## 5. Why convention is insufficient here

Standard membrane repair (silicone caulking, full-surface interfacial polymerization) lacks **self-terminating nanoscale spatial selectivity**: it cannot distinguish a $0.40\ \mathrm{nm}$ active pore from a $5\ \mathrm{nm}$ defect, either leaving pinholes open or burying active pores under a thick polymer overcoat.

## 6. Mechanism

* $d_{\text{pore}}$: Intact selective pore diameter ($0.40\ \mathrm{nm}$). [assumed]
* $d_m$: Hydrodynamic diameter of bulky electropolymerizable monomer ($0.8$ to $3.0\ \mathrm{nm}$; $1.34\ \mathrm{nm}$ champion). [assumed]
* $\delta_{\text{def}}$: Initial pinhole defect area fraction ($0.032\%$ champion; $0.03\%$ to $2.0\%$ swept). [assumed]
* $k_{\text{poly}}$: Effective radial polymer growth rate inside leak-funneled defects ($0.08\ \mathrm{nm/(mM\cdot s)}$). [assumed]
* $S_{\text{after}}$: Post-seal selectivity ($680.4\times$ champion). [hypothesized]
* $\Delta R_{\text{foul}}$: Long-term flux loss from non-covalent monomer adsorption at $0.40\ \mathrm{nm}$ pore rims. [unknown]

### Step 1: Steric Exclusion from Intact Pores
Because $d_m = 1.34\ \mathrm{nm} > 3 d_{\text{pore}}$, monomers cannot enter intact $0.40\ \mathrm{nm}$ channels.

### Step 2: Leak-Funneled Electropolymerization
High ionic/convective flux through $> 2\ \mathrm{nm}$ pinholes delivers monomers into the defect throat, where local current density exceeds the electropolymerization threshold and deposits a cross-linked polymer plug.

### Step 3: Self-Termination
Once the defect narrows to $\le d_m$, steric exclusion blocks further monomer entry and polymerization halts automatically.

## 7. Mathematical model

1. **Defect-Degraded Selectivity:**
   $$S_{\text{eff}} = \frac{(1 - \delta_{\text{def}}) S_{\text{intact}}}{(1 - \delta_{\text{def}}) + \mathcal{L}_{\text{def}} S_{\text{intact}}}$$
2. **Self-Terminating Pore Shrinkage:**
   $$d_{\text{final}} = \max\left(d_m,\ d_{\text{def}} - k_{\text{poly}} c_m t_{\text{seal}}\right) \quad \text{for } d_{\text{def}} > d_m$$

## 8. Physical constraints

* **Thermodynamic entropy ($dS/dt \ge 0$):** Driven irreversibly by external electropolymerization bias ($1.0\ \mathrm{V}$) and monomer chemical free energy.
* **Steric ratio:** Requires $d_m \ge 1.5\,d_{\text{pore}}$ to prevent intact-pore clogging, while leaving sub-$d_m$ defects ($0.6$ to $1.3\ \mathrm{nm}$) unsealed if $d_m$ is too large.

## 9. Contradiction ledger

1. **Sub-$d_m$ defect blind spot:** In `EXP-020`, $72.77\%$ of random trials failed `FAIL_INCOMPLETE_SEAL` when $d_m$ was too large ($> 2.2\ \mathrm{nm}$, leaving $1$–$2\ \mathrm{nm}$ defects unsealed) or healing time was too short.
2. **Pore-mouth bridging:** Even if monomers cannot *enter* $0.40\ \mathrm{nm}$ pores, high monomer concentration ($> 3\ \mathrm{mM}$) can adsorb across the top rim and foul flux.

## 10. Experiment

* **Apparatus:** Defect-seeded $0.40\ \mathrm{nm}$ $\mathrm{Si_3N_4}$/$\mathrm{MoS_2}$ membrane cell with $1.4\ \mathrm{mM}$ $1.34\ \mathrm{nm}$ sulfonated dendrimer-pyrrole monomer and $\mathrm{Ag/AgCl}$ healing electrodes ($1.0\ \mathrm{V}$, $197\ \mathrm{s}$).
* **Controls & Null Result:** Non-polymerizable $1.34\ \mathrm{nm}$ dendrimer control + pre/post-rinse ICP-MS selectivity and water/$\mathrm{Li}^+$ permeance. Null result: post-rinse selectivity $< 50\times$ or flux loss $> 30\%$.

## 11. Expected observations

* **Success branch:** Selectivity jumps from $\sim 15\times$ to $> 250\times$ permanently after rinsing, with $> 90\%$ $\mathrm{Li}^+$ flux preserved.
* **Failure branch:** Monomer bridges across intact pores (flux drops $> 30\%$) or fails to nucleate inside $5\ \mathrm{nm}$ pinholes.

## 12. Magnitudes

| Metric | Value | Source / Basis |
| :--- | :--- | :--- |
| Viable Regime Rate (`EXP-020`) | $2,723 / 10,000$ ($27.23\%$) | 10,000-trial sweep (`0.240 s`) |
| Median Post-Seal Selectivity | $262.3\times$ | `EXP-020` viable median |
| Champion Selectivity Recovery (`#952`) | $15.51\times \to 680.4\times$ ($43.9\times$ gain) | `EXP-020` Trial #952 |
| Champion Flux Retention / Time | $96.2\%$ / $196.8\ \mathrm{s}$ | `EXP-020` Trial #952 ($d_m = 1.34\ \mathrm{nm}$) |

## 13. Applications

* **Nearest-term:** In-situ defect healing for Vector 93 (`KD-ANR`) $\mathrm{Li}^+/\mathrm{Mg}^{2+}$ membranes and 2D graphene/$\mathrm{MoS_2}$ nanofiltration modules.
* **Long-horizon:** Autonomous self-healing barrier films for solid-state electrolytes and hydrogen separation membranes.

## 14. Unresolved questions

1. Can a two-stage monomer cascade ($d_m = 3.0\ \mathrm{nm}$ followed by $d_m = 1.0\ \mathrm{nm}$) seal both $30\ \mathrm{nm}$ tears and $1.2\ \mathrm{nm}$ pinholes without rim bridging?
2. What is the maximum differential pressure ($\Delta P$) a $5\ \mathrm{nm}$ electropolymerized plug can withstand before blow-out?

## 15. Score card

* Originality: 4
* Mathematical consistency: 5
* Physical plausibility: 5
* Testability: 5
* Impact if true: 5
* Cost to test: 4
* **Total:** 28 / 30 | **Confidence:** 72% (steric exclusion and electropolymerization are established; rim-bridging fouling at $0.40\ \mathrm{nm}$ pore mouths is unverified).

## 16. Status

`Virtual-Validated (EXP-020)`
