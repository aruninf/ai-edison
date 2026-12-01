# Vector 96: Retarded-Dipole Nonlinear-Dielectric Impulse Engine

**Status:** Speculative / Wounded (EXP-019, Speculation-License Boundary Probe)
**Confidence:** 8%, basis: standard retarded Maxwell electrodynamics rigorously caps cyclic steady-state thrust at F <= P_rad/c (0.284 uN at 284 W); only an unverified [SPECULATION] vacuum/Abraham-Minkowski recoil asymmetry rectifying 0.9% of the 629 uN reactive near-field force could yield 5.67 uN (19.9x above photon rocket).

> **Speculation License Disclosure (`RESEARCH_PROTOCOL.md`):**
> * **Conservation law / symmetry touched:** Local Newton's Third Law (instantaneous action-reaction) and global electromagnetic momentum conservation ($\mathbf{p}_{\text{mech}} + \mathbf{p}_{\text{EM}} + \mathbf{p}_{\text{vac}} = \text{const}$).
> * **Breaks, evades, or sidesteps:** Standard Maxwell theory *sidesteps* local Newton's Third Law via finite field propagation ($\tau = d/c$), dumping net cyclic impulse into far-field radiation ($\le P_{\text{rad}}/c$). Exceeding $P_{\text{rad}}/c$ without propellant requires a `[SPECULATION]` asymmetric momentum transfer to the quantum vacuum / Abraham-Minkowski background.
> * **Detectable regime:** $3.3\ \mathrm{cm}$ dipole separation, $692.3\ \mathrm{MHz}$, $283.9\ \mathrm{W}$, $Q = 1,986$ inside a $< 10^{-5}\ \mathrm{Pa}$ magnetically shielded vacuum torsion pendulum ($10\ \mathrm{nN}$ resolution).
> * **Predicted magnitude:** Standard physics: $F_{\text{std}} \le 0.284\ \mu\mathrm{N}$. `[SPECULATION]` target: $F_{\text{spec}} = 5.67\ \mu\mathrm{N}$ ($164.9\times$ above thermal/busbar artifacts).

## 1. Name

The Retarded-Dipole Nonlinear-Dielectric Impulse Engine (Sub-Relativistic Retardation-Rectified Propellantless Thrust Probe, RD-NDIE)

## 2. Fundamental problem

Spacecraft propulsion is bound by the Tsiolkovsky rocket equation ($\Delta v = v_e \ln(m_0/m_f)$) and the relativistic photon-rocket floor ($F_{\text{photon}} = P/c \approx 3.3\ \mu\mathrm{N/kW}$ `[established]`). Meanwhile, near-field electromagnetic induction between phase-locked dipoles separated by $d \sim \lambda/4$ generates instantaneous retarded Lorentz forces $10^3\times$ larger than $P/c$ ($629\ \mu\mathrm{N}$ at $284\ \mathrm{W}$), which cancel to zero in linear reciprocal cavities.

## 3. Falsification statement

A $Q = 1,986$ shielded RF cavity containing two phase-locked emitters separated by $d = 3.3\ \mathrm{cm}$ driven at $f = 692.3\ \mathrm{MHz}$ and $P_{\text{in}} = 283.9\ \mathrm{W}$ (one linear copper dipole, one fast-switching nonlinear $\mathrm{BaTiO_3/HfZrO_2}$ ferroelectric element synchronized to retarded arrival $\tau = d/c = 0.11\ \mathrm{ns}$), mounted on a $10\ \mathrm{nN}$-resolution torsion pendulum inside a $< 10^{-5}\ \mathrm{Pa}$ vacuum chamber with mu-metal geomagnetic shielding ($\ge 500\times$) and inverted-orientation nulling:
1. Thrust must exceed **$10\times$ the photon-rocket limit** ($F \ge 2.84\ \mu\mathrm{N}$, target $5.67\ \mu\mathrm{N}$) and reverse sign cleanly when the cavity is rotated $180^\circ$ on the balance;
2. Switching off the nonlinear element's phase lock ($\Delta \phi = 0$ or $180^\circ$) at identical $283.9\ \mathrm{W}$ thermal dissipation must drop thrust to $\le 0.3\ \mu\mathrm{N}$, proving non-thermal origin.

The `[SPECULATION]` hypothesis is **killed** (and standard Maxwell radiation-reaction confirmed) if net reversible thrust is $\le 0.3\ \mu\mathrm{N}$ or fails to vanish when phase-lock is broken at constant thermal power.

## 4. Hypothesis

`[SPECULATION]` In classical mechanics, Newton's Third Law assumes instantaneous force transmission ($\mathbf{F}_{12}(t) + \mathbf{F}_{21}(t) = 0$). In Maxwell electrodynamics, finite propagation delay $\tau = d/c$ breaks instantaneous action-reaction whenever two dipoles oscillate out of phase, producing a $629\ \mu\mathrm{N}$ instantaneous near-field imbalance at $284\ \mathrm{W}$. While linear Maxwell theory guarantees this reactive momentum averages to zero over a closed cycle, we test whether modulating a nonlinear ferroelectric receiver's susceptibility $\chi(t)$ in phase with the retarded pulse rectifies a $0.9\%$ fraction ($5.67\ \mu\mathrm{N}$) via asymmetric Abraham-Minkowski / vacuum-field recoil, exceeding the $0.284\ \mu\mathrm{N}$ photon ceiling.

## 5. Why convention is insufficient here

Standard photon rockets are capped at $3.3\ \mu\mathrm{N/kW}$, requiring megawatts of solar/nuclear power for millinewton thrust. Conversely, previous propellantless cavity claims (e.g., tapered microwave cavities) operated without retarded phase-locked emitters and suffered thermal-outgassing and DC-busbar Lorentz artifacts ($0.03$ to $10\ \mu\mathrm{N}$) that drowned any real signal.

## 6. Mechanism

* $c$: Speed of light in vacuum ($2.9979 \times 10^8\ \mathrm{m/s}$). [established]
* $d$: Dipole separation ($0.033\ \mathrm{m}$, $\tau_{\text{ret}} = 0.11\ \mathrm{ns}$). [assumed]
* $f, Q$: Drive frequency ($692.3\ \mathrm{MHz}$) and cavity quality factor ($1,986$). [assumed]
* $F_{\text{std}}$: Maximum directional far-field photon thrust ($0.284\ \mu\mathrm{N}$). [established]
* $F_{\text{near}}$: Peak oscillatory retarded Lorentz force ($629.0\ \mu\mathrm{N}$). [derived]
* $\eta_{\text{vac}}$: Hypothetical nonlinear vacuum-recoil rectification fraction ($0$ in standard QED/Maxwell; $0.009$ tested in Trial `#719`). [SPECULATION] / [unknown]

### Step 1: Retarded Near-Field Generation
Emitter A launches a $692.3\ \mathrm{MHz}$ near-field pulse across $d = 3.3\ \mathrm{cm}$ ($\theta_{\text{ret}} = \omega d/c = 0.48\ \mathrm{rad}$), generating a $629.0\ \mu\mathrm{N}$ instantaneous reactive force.

### Step 2: Nonlinear Susceptibility Switching (`[SPECULATION]`)
Receiver B modulates $\varepsilon_r(t)$ at $692.3\ \mathrm{MHz}$ synchronized to $\tau_{\text{ret}}$ to test for non-canceling Abraham-Minkowski / vacuum momentum transfer.

### Step 3: Torsion-Balance Artifact Rejection
Mu-metal shielding ($\ge 500\times$) and constant-power phase-unlocking reject thermal radiation recoil and geomagnetic Lorentz forces ($0.034\ \mu\mathrm{N}$ total artifact floor).

## 7. Mathematical model

1. **Standard Photon Ceiling:**
   $$F_{\text{std}} = \eta_{\text{dir}} \frac{P_{\text{rad}}}{c} \le 0.30 \frac{P_{\text{in}}}{c} \quad [\mathrm{W} / (\mathrm{m/s}) = \mathrm{N}]$$
2. **Retarded Near-Field Force:**
   $$F_{\text{near,peak}} = \frac{\mu_0 I_{\text{circ}}^2 L_{\text{eff}}^2}{4\pi d^2} \left|\sin\left(\frac{\omega d}{c}\right)\right|, \quad I_{\text{circ}} = \sqrt{\frac{Q P_{\text{in}}}{Z_0}}$$
3. **Artifact Floor:**
   $$F_{\text{art}} = \frac{2 \sigma_{\text{SB}} T^3 \Delta T A}{c} + \frac{I_{\text{DC}} \ell_{\text{bus}} B_{\text{Earth}}}{S_{\text{shield}}}$$

## 8. Physical constraints

* **Standard Momentum Conservation:** Unless `[SPECULATION]` vacuum recoil exists, Noether's theorem for spatial translation invariance strictly requires $\langle F_{\text{net}} \rangle \le P_{\text{rad}} / c = 0.284\ \mu\mathrm{N}$.
* **Detectability Window (`EXP-019`):** Only $5 / 10,000$ ($0.05\%$) of random configurations achieve $F_{\text{spec}} > 10 F_{\text{std}}$ and $> 5\times$ the $10\ \mathrm{nN}$ noise floor.

## 9. Contradiction ledger

1. **Noether & Maxwell Conservation Wall:** In standard classical and quantum electrodynamics, any closed cyclic modulation of $\varepsilon_r(t)$ radiates sideband photons that carry away the exact opposite momentum $-\Delta \mathbf{p}$, recovering $F \le P_{\text{rad}}/c$.
2. **Ultra-narrow detectability window:** $84.06\%$ of `EXP-019` trials fall below the $10\ \mathrm{nN}$ torsion-balance floor and $15.89\%$ are indistinguishable from a standard photon rocket.
3. **Sub-nanosecond $\mathrm{BaTiO_3}$ loss:** Switching $\varepsilon_r$ at $692\ \mathrm{MHz}$ incurs high ferroelectric hysteresis loss ($\tan\delta$), heating the receiver and mimicking thrust via thermal radiation.

## 10. Experiment

* **Apparatus:** $692.3\ \mathrm{MHz}$, $283.9\ \mathrm{W}$ copper + $\mathrm{BaTiO_3}$ dipole pair inside a $10^{-5}\ \mathrm{Pa}$ vacuum chamber on a $10\ \mathrm{nN}$ torsion balance, mu-metal shielded ($500\times$), with optical fiber RF feed (eliminating DC busbar Lorentz artifacts).
* **Controls & Null Result:** $180^\circ$ physical reversal and $\Delta \phi = 0^\circ$ constant-power phase-unlocked run. Null result: $F \le 0.3\ \mu\mathrm{N}$.

## 11. Expected observations

* **Success branch (`[SPECULATION]`):** Reversible thrust of $5.67\ \mu\mathrm{N}$ ($19.9\times$ photon limit), collapsing to $\le 0.3\ \mu\mathrm{N}$ when phase lock is disabled at identical $283.9\ \mathrm{W}$ heat load.
* **Failure branch (Standard Physics):** Reversible thrust $\le 0.284\ \mu\mathrm{N}$, confirming standard Maxwell momentum conservation.

## 12. Magnitudes

| Metric | Value | Source / Basis |
| :--- | :--- | :--- |
| Standard Photon Ceiling (`#719`) | $0.284\ \mu\mathrm{N}$ | `[established]` $0.30 P_{\text{in}} / c$ |
| Peak Reactive Near-Field | $629.0\ \mu\mathrm{N}$ | `EXP-019` Trial #719 ($Q = 1,986$) |
| `[SPECULATION]` Target Thrust | $5.67\ \mu\mathrm{N}$ ($19.9\times$ photon) | `EXP-019` Trial #719 ($\eta_{\text{vac}} = 0.9\%$) |
| Thermal + Busbar Artifact Floor | $0.034\ \mu\mathrm{N}$ ($\mathrm{SNR} = 164.9\times$) | `EXP-019` Trial #719 |
| Clean Falsification Window | $5 / 10,000$ ($0.05\%$) | `EXP-019` 10,000-trial sweep |

## 13. Applications

* **Nearest-term:** High-SNR null-test platform for ruling out thermal/Lorentz artifacts in propellantless-cavity claims.
* **Long-horizon (`[SPECULATION]`):** Propellantless station-keeping thrusters for deep-space cubesats if any $> P/c$ anomaly survives null controls.

## 14. Unresolved questions

1. Can any known nonlinear ferroelectric switch $\varepsilon_r$ at $692\ \mathrm{MHz}$ without $\tan\delta$ losses exceeding the $284\ \mathrm{W}$ thermal budget?
2. Does quantum-electrodynamic (QED) dynamical Casimir back-reaction strictly forbid $\eta_{\text{vac}} > 0$ even in non-equilibrium driven media?

## 15. Score card

* Originality: 5
* Mathematical consistency: 4
* Physical plausibility: 1
* Testability: 4
* Impact if true: 5
* Cost to test: 3
* **Total:** 22 / 30 | **Confidence:** 8% (standard Maxwell/Noether conservation forbids exceeding P/c; 8% reflects only the experimental falsification value of the high-SNR null test).

## 16. Status

`Speculative / Wounded (EXP-019, Speculation-License Boundary Probe)`
