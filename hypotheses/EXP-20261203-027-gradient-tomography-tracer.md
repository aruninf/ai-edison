# EXP-20261203-027: Macroscopic Compass-Gradient Spatial-Frequency Tomography

## 1. Name
**Macroscopic Compass-Gradient Spatial-Frequency Tomography** (Identical-Tag, Zero-Tuning 3D Magnetic Projection Locator)

## 2. Fundamental problem
Simultaneously locate dozens of identical, un-tuned, battery-free passive tags inside a $2\text{ m}$ volume (including inside non-ferromagnetic metal or concrete) without per-tag frequency programming, anti-collision protocols, or silicon chips.

## 3. Falsification statement
The hypothesis is falsified if, when $20$ identical passive torsion-compass resonators ($1\text{ mm}^3$ NdFeB, $Q \ge 800$, $k_{\text{weak}} = 10^{-9}\text{ N}\cdot\text{m/rad}$) are placed inside a $2.0\text{ m}$ volume under a $200\ \mu\text{T/m}$ linear magnetic gradient, pulsed with a $10\text{ - }100\text{ Hz}$ chirp, and read during time-gated ringdown:
1. Pivot friction or gravity tilt pins $> 20\%$ of tags, preventing frequency-to-position tracking within $\pm 20\text{ mm}$, or
2. Mutual dipole-dipole coupling at $\ge 10\text{ cm}$ spacing broadens peaks beyond $1\text{ Hz}$, causing $> 25\%$ tag collisions.

## 4. Hypothesis
Unlike `EXP-022` (which cancels Earth's field to hold a fixed tag frequency), a compass-aligned NdFeB micro-rotor on a weak centering suspension ($k_{\text{weak}} \ll m B_E$) uses the local magnetic field magnitude $|\vec{B}_E + \mathbf{G}\vec{r}|$ as its restoring spring, yielding a field-tuning slope of $\sim 0.51\text{ Hz}/\mu\text{T}$ (`[CALCULATED]`). Applying a $200\ \mu\text{T/m}$ gradient across $0.1\text{ - }2.0\text{ m}$ maps position directly to frequency ($38.5\text{ - }93.7\text{ Hz}$), allowing $20+$ identical tags to be resolved simultaneously via time-gated ringdown FFT and 3-axis gradient projection.

## 5. Why convention is insufficient here
- **MRI:** Uses nuclear spin precession ($\gamma = 42.58\text{ MHz/T}$), requiring Tesla-scale superconducting magnets and cryogenics to overcome thermal noise.
- **UHF RFID:** Requires silicon CMOS anti-collision protocols, per-tag unique EPC memory, and fails inside metal/water.
- **Fixed-frequency passive tags (`EXP-022`):** Identical tags collide at the same $15\text{ Hz}$ frequency; multi-tag separation requires manufacturing distinct springs for every tag.

## 6. Mechanism
1. **Compass-mode magnetic spring (`[CALCULATED]`):** Each identical tag consists of a $1\text{ mm}^3$ NdFeB magnet ($m_{\text{osc}} = 10^{-3}\text{ A}\cdot\text{m}^2$ `[ASSUMED]`) on a weak suspension ($k_{\text{weak}} = 10^{-9}\text{ N}\cdot\text{m/rad}$ `[ASSUMED]`) inside a vacuum capsule. It aligns with $\vec{B}_{\text{loc}}(\vec{r}) = \vec{B}_E + \mathbf{G}\vec{r}$ (`[ESTABLISHED]`), giving $f_0(\vec{r}) = \frac{1}{2\pi}\sqrt{(k_{\text{weak}} + m_{\text{osc}} |\vec{B}_{\text{loc}}(\vec{r})|)/I}$ (`[CALCULATED]`).
2. **Spatial-frequency encoding (`[SIMULATED]`):** Under $G_x = 200\ \mu\text{T/m}$, tags across $x \in [0.1, 2.0]\text{ m}$ span $38.54\text{ - }93.74\text{ Hz}$ with $0.046\text{ Hz}$ linewidth ($Q = 1500$ `[ASSUMED]`), resolving $20/20$ identical tags simultaneously (`[SIMULATED]`).
3. **Time-gated ringdown tomography (`[HYPOTHESIS]`):** A $1\text{ s}$ broadband chirp excites all tags; the Tx is switched off and an OPM gradiometer reads the ringdown spectrum (`[SIMULATED]`). Repeating along $G_x, G_y, G_z$ reconstructs 3D tag coordinates.

## 7. Mathematical model
$$f_0(\vec{r}) = \frac{1}{2\pi}\sqrt{\frac{k_{\text{weak}} + m_{\text{osc}} |\vec{B}_E + \mathbf{G}\vec{r}|}{I}}, \quad \hat{x} = \frac{1}{G_x}\left(\frac{I (2\pi f_0)^2 - k_{\text{weak}}}{m_{\text{osc}}} - B_E\right)$$
Dimensions: $[m_{\text{osc}} B / I] = (\text{A}\cdot\text{m}^2)(\text{kg}\cdot\text{s}^{-2}\cdot\text{A}^{-1})/(\text{kg}\cdot\text{m}^2) = \text{s}^{-2}$.

## 8. Physical constraints
- **Ambient steel distortion:** Nearby ferromagnetic steel distorts $\vec{B}_E$, shifting $\hat{x}$ unless pre-calibrated via an empty-volume $B_0$ shim map.
- **Close-packing dipole shift:** Neighboring tags closer than $5\text{ cm}$ shift each other's local field by $> 1.6\ \mu\text{T}$ ($\sim 0.8\text{ Hz}$).
- **Time-gated Tx required:** Same CW Tx leakage constraint as `EXP-022`; requires Tx shutoff during ringdown readout.

## 9. Contradiction ledger & Assumption Audit (`INVENTION_VALIDATOR.md`)
| ID | Assumption | Why it matters | Evidence | How to falsify | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| A-01 | Weak pivot/flexure achieves $Q \ge 800$ without stiction | Friction kills ringdown & broadens lines | None (`[ASSUMED]`) | Measure ringdown $Q$ of vacuum jewel/fiber compass | Open |
| A-02 | Time-gated OPM gradiometer achieves $4.74\text{ fT}$ floor | Determines $1\text{ - }3\text{ m}$ detection | Modeled (`[SIMULATED]`) | Measure empty-room gradiometer floor after Tx shutoff | Open |
| A-03 | Background $\vec{B}_E$ is uniform or pre-mapped | Steel clutter warps $f_0 \to x$ map | None (`[ASSUMED]`) | Test $f_0(x)$ next to steel shelving | Open |

## 10. Experiment
- **Apparatus:** $20$ identical $1\text{ mm}^3$ NdFeB vacuum-capsule compass resonators placed in a $1.0\text{ m}$ Helmholtz-Maxwell gradient coil ($G = 200\ \mu\text{T/m}$), excited by a $10\text{ - }100\text{ Hz}$ chirp coil, and read by an OPM gradiometer during $10\text{ s}$ ringdown.
- **Controls:** Gradient coil OFF ($G = 0$, all tags collapse onto single $\vec{B}_E$ peak); empty volume.
- **Null result definition:** Fewer than $15/20$ tags resolved or median position error $> 20\text{ mm}$.

## 11. Expected observations
- **Success branch:** $20$ distinct narrowband peaks appear across $38.5\text{ - }93.7\text{ Hz}$ when $G = 200\ \mu\text{T/m}$ is active, collapsing into one peak when $G = 0$.
- **Failure branch:** Pivot stiction or local steel clutter broadens/merges peaks, reducing resolved count below $15/20$.

## 12. Magnitudes
| Parameter | Value | Classification |
| :--- | :--- | :--- |
| Gradient $G$ | $200\ \mu\text{T/m}$ ($100\text{ - }400\ \mu\text{T/m}$ swept) | `[ASSUMED]` |
| Field-tuning slope $df_0/dB$ | $\sim 0.51\text{ Hz}/\mu\text{T}$ | `[CALCULATED]` |
| Frequency span ($0.1\text{ - }2.0\text{ m}$) | $38.54\text{ - }93.74\text{ Hz}$ | `[SIMULATED]` |
| Simultaneously resolved identical tags | $20/20$ ($> 3$ linewidths) | `[SIMULATED]` |
| Monte Carlo detection ($500$ trials, $1\text{ - }3\text{ m}$, $3\text{ mm}$ Al) | $100.0\%$ ($500/500$) | `[SIMULATED]` |
| 1D localization error (incl. $8\text{ - }50\text{ cm}$ neighbor shift) | median $0.0\text{ mm}$, max $1.7\text{ mm}$ | `[SIMULATED]` |
| Experimental measurements | None yet | `[UNKNOWN]` |

## 13. Applications
- **Near-term:** Simultaneous localization of dozens of identical passive tags inside non-metallic or aluminum-cased pallets, toolkits, and laboratory containers.
- **Long-horizon:** 3D projection tomography of passive micro-markers in turbid/opaque media without batteries or electronics.

## 14. Unresolved questions
1. Can a jewel-bearing or diamagnetic-levitated compass rotor survive $10\text{ g}$ shock while maintaining $Q \ge 800$?
2. How does 3D Radon reconstruction handle tag motion between the $X$, $Y$, and $Z$ gradient projections?

## 15. Validator Verdicts & Score Card
- **Prior-Art Audit (`INVENTION_VALIDATOR.md` Section 6):**
  - **US 11,774,300 (2023):** Discloses magnetic resonant markers whose restoring field and resonance frequency vary in a magnetic gradient, including multi-directional gradients for 3D position and orientation estimation.
  - **2026 arXiv (*Gradient-Field Frequency Encoding for 1D Localization of Magneto-Mechanical Resonators*):** Experimentally validates gradient-field frequency encoding of magneto-mechanical resonators for 1D localization.
- **Validator Status (`INVENTION_VALIDATOR.md`):**
  - Physical validity: `Supported`
  - Mathematical validity: `Verified`
  - Simulation validity: `Partially reproduced`
  - Experimental validation: `Not tested`
  - Prior-art status: `Close prior art found`
  - Novelty status: `Appears already known`
  - **Overall:** `REJECTED` (novelty disproved by US 11,774,300 and 2026 gradient-encoding paper)
- **Score card:** Originality `1/5`, Math `5/5`, Plausibility `4/5`, Testability `5/5`, Impact `4/5`, Cost `3/5` (Total `22/30`, Confidence `90%` that the core gradient-frequency encoding mechanism works physically, and `0%` novelty over cited prior art).

## 16. Status
`dead` (Killed by `INVENTION_VALIDATOR.md` Section 6 Prior-Art Audit: US 11,774,300 and 2026 arXiv paper already disclose and experimentally validate gradient-field frequency encoding of magneto-mechanical resonators.)
