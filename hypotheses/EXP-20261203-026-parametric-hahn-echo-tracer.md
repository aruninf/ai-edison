# EXP-20261203-026: Classical Parametric Phase-Conjugation Echo (Hahn Echo) Tracer

## 1. Name
**Classical Parametric Phase-Conjugation Echo Tracer** (Zero-Battery, Clutter-Free Time-Domain Hahn Echo Locator)

## 2. Fundamental problem
Trace a passive, battery-free tag in environments dominated by strong linear clutter and transmitter ringing (reverberant rooms, steel hulls, metal-cluttered warehouses) without relying on continuous-wave frequency separation or single-resonator narrowband lock.

## 3. Falsification statement
The hypothesis is falsified if, when an ensemble of $M = 64$ distributed-frequency micro-resonators ($f_k \in [480, 520]\text{ Hz}$, $Q \ge 1500$) is excited by Pulse 1 ($500\text{ Hz}$, $30\text{ ms}$ at $t = 0$) followed by parametric Pulse 2 ($1000\text{ Hz}$, $40\text{ ms}$ at $t = \tau$):
1. No coherent echo burst $> 2\times$ the pre-echo baseline appears at $t \approx 2\tau + t_{p2}/2$ while the transmitter is off, or
2. Linear structural clutter (a single damped resonator or reverberant wall) produces a comparable echo burst at $t = 2\tau$.

## 4. Hypothesis
An ensemble of $M$ passive resonators with frequencies distributed across $[f_0 - \Delta f/2, f_0 + \Delta f/2]$ rapidly dephases after Pulse 1 ($f_0$) into a near-zero net dipole moment. Applying a short parametric pulse at $2 f_0$ at $t = \tau$ generates a phase-conjugated idler component ($2\omega_0 - \omega_k$ with inverted phase $-\delta_k \tau$), causing all $M$ resonators to spontaneously rephase at $t = 2\tau$ into a sharp, coherent echo burst while linear clutter decays monotonically and the transmitter is completely off.

## 5. Why convention is insufficient here
- **NMR / MRI Hahn Echo:** Requires nuclear spins, Tesla-scale static fields, and cryogenics/massive coils; signal from a $1\text{ mm}$ tag is below noise at $1\text{ m}$.
- **Linear passive tags (RFID, SAW, single resonators):** Emit only during or immediately after excitation, overlapping with wall/clutter reverberation and transmitter ringdown.
- **CW Subharmonic tags (`EXP-022`):** Suffer transmitter subharmonic leakage during readout unless time-gated, and a single resonator cannot rephase after dephasing.

## 6. Mechanism
1. **Excitation & rapid dephasing (`[modeled]`):** Pulse 1 ($f_0 = 500\text{ Hz}$, $30\text{ ms}$) excites $M = 64$ resonators spread across $40\text{ Hz}$ (`[assumed]`). Within $1/\Delta f = 25\text{ ms}$, the individual oscillators acquire distinct phases $\phi_k(\tau) = \delta_k \tau$, canceling their net external field.
2. **Parametric phase conjugation (`[established]`):** At $t = \tau$, Pulse 2 ($2 f_0 = 1000\text{ Hz}$, $h = 0.12$, $40\text{ ms}$ `[assumed]`) mixes with each oscillator via $\cos(2\omega_0 t)\cos(\omega_k t + \phi_k) \to \frac{1}{2}\cos((2\omega_0 - \omega_k)t - \phi_k)$, inverting the accumulated phase $\phi_k \to -\phi_k$.
3. **Coherent echo burst at $t = 2\tau$ (`[modeled]`):** Over $[\tau, 2\tau]$, each oscillator evolves by $+\delta_k \tau$, reaching $\Phi_k(2\tau) = -\delta_k \tau + \delta_k \tau = 0$ simultaneously. All $M$ resonators emit a coherent echo burst ($144.5\text{ - }163.3\times$ above pre-echo baseline in deterministic runs; median $5.2\times$ with $0.5\%$ random frequency jitter) while Tx is off.
4. **Clutter immunity & ID encoding (`[hypothesized]`):** Linear clutter lacks $2 f_0$ parametric phase conjugation and decays monotonically; tag ID is encoded in the center frequency $f_0$ or echo bandwidth $\Delta f$.

## 7. Mathematical model
$$\ddot{x}_k + \frac{\omega_k}{Q}\dot{x}_k + \omega_k^2 \left(1 + h(t)\cos(2\omega_0 t)\right)x_k = \omega_0^2 f_{\text{p1}}(t), \quad \omega_k = \omega_0 + \delta_k$$
Phase at $t = 2\tau$:
$$\Phi_k(2\tau) = -\delta_k \tau + \int_{\tau}^{2\tau} \delta_k\,dt = 0 \quad \forall k \in \{1 \dots M\}$$
Dimensions: $[\omega_k] = \text{s}^{-1}$, $[\tau] = \text{s}$, $[\Phi_k] = \text{rad}$ (dimensionless).

## 8. Physical constraints
- **High $Q$ required for long $\tau$:** Echo amplitude decays as $e^{-2\tau \omega_0 / Q}$; observing an echo at $2\tau = 0.70\text{ s}$ at $500\text{ Hz}$ requires $Q \ge 1500$.
- **Parametric pulse threshold:** Pulse 2 requires sufficient pump-duration product $h \cdot t_{p2} \cdot \omega_0 \sim \pi/2$ to achieve strong phase conjugation; in simulation, $h = 0.12$ over $40\text{ ms}$ ($20$ cycles) also amplifies the conjugated mode above the dephased baseline.

## 9. Contradiction ledger
1. **Sensitivity to frequency jitter:** In the 200-trial Monte Carlo sweep (`exp026_parametric_echo_tracer_sweep.py`), $0.5\%$ random frequency jitter reduced median Echo/Baseline gain from $\sim 160\times$ to $5.2\times$ (min $2.2\times$).
2. **Physical implementation:** Requires an array of $M = 16\text{ - }64$ micro-resonators (magnetic or elastic) with $Q \ge 1500$ in one package, increasing fabrication complexity over a single-resonator tag.

## 10. Experiment
- **Apparatus:** Array of $16\text{ - }64$ vacuum-packaged MEMS/piezo or magneto-elastic resonators spanning $480\text{ - }520\text{ Hz}$ ($Q \ge 1500$), driven by a function generator delivering Pulse 1 ($500\text{ Hz}$, $30\text{ ms}$) and Pulse 2 ($1000\text{ Hz}$, $40\text{ ms}$ at $\tau = 0.25\text{ s}$), observed by a pickup coil/accelerometer during $t \in [0.40, 0.65]\text{ s}$.
- **Controls:** Single-frequency resonator or bare metal plate (verifies zero echo at $2\tau$).
- **Null result definition:** Peak amplitude in $[2\tau, 2\tau + 50\text{ ms}]$ is $< 2\times$ the pre-echo baseline in $[2\tau - 80\text{ ms}, 2\tau - 30\text{ ms}]$.

## 11. Expected observations
- **Success branch:** A sharp $500\text{ Hz}$ echo burst peaks at $t \approx 2\tau + 27\text{ ms}$ ($0.527\text{ s}$ for $\tau = 0.25\text{ s}$) with amplitude $5\times$ to $160\times$ above pre-echo baseline while Tx is completely off.
- **Failure branch:** $Q < 500$ damps the ensemble before $2\tau$, or insufficient $h \cdot t_{p2}$ fails to conjugate phase, leaving a monotonically decaying baseline.

## 12. Magnitudes
| Parameter | Value | Classification |
| :--- | :--- | :--- |
| Center frequency $f_0$ / Span $\Delta f$ | $500\text{ Hz}$ / $40\text{ Hz}$ | `[assumed]` |
| Ensemble size $M$ | $64$ resonators | `[assumed]` |
| Pulse 1 ($f_0$) / Pulse 2 ($2 f_0$, $h=0.12$) | $30\text{ ms}$ / $40\text{ ms}$ | `[assumed]` |
| Deterministic Echo/Baseline ($\tau = 0.15, 0.25, 0.35\text{ s}$) | $163.3\times$, $161.9\times$, $144.5\times$ | `[modeled]` |
| Monte Carlo Echo/Baseline ($200$ trials, $0.5\%$ jitter) | median $5.2\times$ (min $2.2\times$, max $17.9\times$) | `[modeled]` |
| Echo timing offset from $2\tau$ | median $26.9\text{ ms}$ | `[modeled]` |
| Benchtop measured values | None yet | `[unmeasured]` |

## 13. Applications
- **Near-term:** Clutter-immune tagging in reverberant industrial/warehouse environments where Tx ringdown and linear reflections mask continuous-wave tags.
- **Long-horizon:** Time-domain echo barcodes where $\tau$-swept readout isolates tagged objects from arbitrary linear backgrounds.

## 14. Unresolved questions
1. What is the minimum $M$ ($8, 16, 32$) that preserves $> 10\text{ dB}$ echo/baseline contrast under $0.5\%$ fabrication tolerance?
2. How does a 2-pulse echo behave when implemented with magnetic dipoles inside a $3\text{ mm}$ aluminum enclosure?

## 15. Score card
- Originality: `5/5`
- Mathematical consistency: `5/5`
- Physical plausibility: `4/5`
- Testability: `4/5`
- Impact if true: `4/5`
- Cost to test: `3/5`
- **Total score:** `25/30`
- **Confidence:** `73%` (Exact phase-conjugation math and 200-trial $M=64$ simulation confirm coherent $2\tau$ echo burst; $M$-resonator array fabrication cost is the main practical hurdle.)

## 16. Status
`live`
