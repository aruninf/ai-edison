# Universal Research Methodology and Discovery Protocols

This document defines the formal scientific principles, simulation standards, hypothesis structures, and validation rules governing all work in the AI Edison discovery repository.

## 1. The Universal In Silico Discovery Standard

Historically, foundational breakthroughs (such as fire, gravity, electricity, and X-rays) did not begin by designing a gadget. They began by noticing an **unexplained natural coupling, symmetry break, or hidden invariant** that already existed in nature everywhere, yet was ignored or averaged out by convention.

This repository therefore separates **phenomenon discovery** from **device engineering**:
0. **Unnoticed-Reality & Dropped-Term Audit (Before Device Design):** Identify what standard textbook approximations discard (higher-order cross-couplings, non-equilibrium fluctuations, boundary asymmetries, geometric phases, or neglected transient regimes) and ask what physical law or natural effect lives inside those dropped terms.
0.5. **Cross-Domain Synthesis (4-Step Two-Specialist Collision):** A single isolated discovery rarely unlocks a complete breakthrough. Pair two distinct phenomena from **unrelated physical domains** using a repeatable 4-step recipe:
    * *Step 1 (Bottleneck Extraction):* Isolate Domain A's hard physical limit in one equation or number.
    * *Step 2 (Unrelated Domain Scan):* Select Domain B with zero traditional overlap with Domain A.
    * *Step 3 (Variable & Scale Matching):* Map Domain B's control variable onto Domain A's bottleneck, verifying immediately that timescales ($\tau_B \sim \tau_A$) and energy scales ($W_B > k_B T$) match.
    * *Step 4 (Literature Overlap Gate):* Verify the merged mechanism is not an existing named effect before advancing to simulation.
1. **Broad Domain Agnosticism:** The AI Edison framework applies to any inventive problem or natural phenomenon that can be modeled: novel materials, chemical catalysts, alternative thermodynamic cycles, kinetic mechanisms, or computing substrates.
2. **First-Principles Constraints:** Every simulation is strictly bound by fundamental physical laws:
   * Mass and Energy Conservation ($\sum \dot{E}_{in} = \sum \dot{E}_{out} + \frac{dE_{sys}}{dt}$)
   * Momentum Conservation ($\sum \mathbf{F} = \frac{d\mathbf{p}}{dt}$)
   * The Second Law of Thermodynamics ($\Delta S_{universe} \ge 0$)
   * Quantum and continuum governing equations (Schrodinger, Navier-Stokes, Maxwell, Fourier, Arrhenius kinetics)
3. **High-Throughput In Silico Testing (10,000+ Runs):** Rather than building a physical prototype that takes weeks and costs capital, the virtual model is stressed across 10,000+ variations in composition, geometry, boundary loads, and ambient temperatures.
4. **Falsification Velocity:** 99.9 percent of candidates will fail or exhibit unphysical numerical artifacts. The engine identifies and discards non-viable variants automatically in seconds.
5. **Physical / Real-World Transfer:** Only candidates that achieve verified theoretical stability, superior performance metrics over current state of the art, and realistic synthesis or fabrication viability graduate to physical production.

## 2. Hypothesis Formulation Standard

Every proposed invention must be formalized using the template in [experiment-template.md](frameworks/experiment-template.md) before executing virtual sweeps.

A valid hypothesis must define:
* **Mechanism:** What specific physical, chemical, or informational principle produces the effect?
* **Governing Model:** What mathematical or computational equations describe the system?
* **Falsification Threshold:** What quantified metric determines that the candidate is ineffective or non-viable?
* **State of the Art Baseline:** What is the gold-standard legacy benchmark, and what is its quantified performance?

## 3. Benchmarking Against the State of the Art

Never evaluate an invention in isolation. Every measurement must compare directly against existing solutions:
* **Materials and Chemistry:** Yield strength, thermal stability, ionic conductivity, catalytic turnover frequency, and synthesis complexity compared to commercial benchmarks.
* **Energy Systems:** Specific energy (Wh/kg), power density (W/kg), and thermodynamic round-trip efficiency ($\eta$) compared to current lithium-ion, combustion, or fuel-cell technology.
* **Mechanical Systems:** Force density, power-to-weight ratio, wear lifecycle, and friction coefficient compared to brushless electric motors and hydraulic actuators.
* **Computing and Information:** Operations per joule (energy efficiency), latency, silicon area, or material footprint compared to CMOS silicon baselines.

## 4. Integrity and Scientific Rigor

* Negative results are documented with the exact same rigor as successful outcomes.
* If a virtual simulation displays anomalous performance (e.g. apparent over-unity energy, infinite conductivity, or frictionless motion), the primary assumption must always be numerical divergence, mesh instability, or boundary leakage until independently proven otherwise.

## 5. Uncensored Discovery Protocol

All new hypothesis generation and first-principles reasoning must strictly follow the hardened rules defined in [RESEARCH_PROTOCOL.md](RESEARCH_PROTOCOL.md). 

Key mandatory directives:
* **Anti-Hedge Protocol:** Zero banned phrases (*promising, cutting-edge, revolutionary, robust, etc.*), mandatory magnitude obligations, and numeric confidence ratings.
* **Falsification-First Order:** Falsification conditions must precede mechanism description.
* **10-Axis Diversity Matrix:** Explorations must differ on at least 4 of 10 fundamental physical axes.
* **Explicit Contradiction Ledger:** All contradictions, edge-case failures, and unresolved limitations must be logged and published.
* **Dead-Hypothesis Carcass Retention:** Falsified ideas remain in the record as negative discoveries.

## 6. Related Work & Automated Falsification Context

Our Popperian falsification-first design aligns with recent work on AI-Generated Science (AIGS), notably Liu et al. (2024), *"AIGS: Generating Science from AI-Powered Automated Falsification"* ([arXiv:2411.11910](https://arxiv.org/abs/2411.11910), [Baby-AIGS](https://github.com/AgentForceTeamOfficial/Baby-AIGS)). Key methodological lessons incorporated from that line of work:

* **Single-Factor Ablation Discipline:** In Baby-AIGS, human evaluation found that automated falsification scored 1.80/2.00 on identifying important factors but only 1.00/2.00 on ablation consistency and 0.95/2.00 on conclusion correctness when multiple variables shifted at once. Phase 6 experiments and simulation sweeps in this repository therefore isolate one control variable per ablation against a fixed baseline.
* **Diversity-Driven Multi-Sampling:** Selecting candidate mechanisms with minimal textual/structural overlap against prior turns prevents mode collapse during Phase 2 divergence.
* **Executable Verification Scaffolds:** Just as Baby-AIGS pairs a constrained Domain-Specific Language (DSL) with an execution agent to achieve near-100% run reliability, this repository enforces standalone pure-Python Monte Carlo sweeps (`hypotheses/simulations/exp*.py`) with zero external dependencies.
* **Scope Distinction:** Whereas Baby-AIGS targets empirical machine-learning benchmarks (data engineering, instruction alignment, language modeling), First-Principles Falsifier applies Popperian falsification to zero-retrieval physics, dimensional consistency, conservation laws, and thermodynamic bounds.

## 7. Mandatory Invention Validation Gate

Before any discovery dossier can be marked `live` or promoted for physical prototyping, it must pass the full review protocol in [INVENTION_VALIDATOR.md](INVENTION_VALIDATOR.md):
* **8-Label Evidence Discipline:** Every critical claim and magnitude must carry one of `[ESTABLISHED]`, `[MEASURED]`, `[SIMULATED]`, `[CALCULATED]`, `[ASSUMED]`, `[HYPOTHESIS]`, `[UNKNOWN]`, or `[CONTRADICTED]`. Never promote an assumption or simulation to experimental fact.
* **Assumption & Code Audit:** Extract all assumptions into an Assumption Audit Table, inspect and execute the actual simulation code (checking two-way paths, finite-geometry boundaries, transmitter leakage, receiver noise floors, stochastic Langevin thermal noise, $P_d$, and $P_{\text{fa}}$), and assign a code-audit verdict (`CODE CONSISTENT`, `PARTIALLY CONSISTENT`, or `NOT CONSISTENT`).
* **Prior-Art & Novelty Gate:** Run the single-sentence novelty test and prior-art table; reject parameter/packaging/application tweaks or known circuit topologies under Phase 4.6 / Phase 5.
* **Separate Verdict Table:** Report independent verdicts across all 7 areas (Physical, Mathematical, Simulation, Experimental, Prior-Art, Novelty, Practical Feasibility). Never mark a dossier `live` if its validator status is `REJECTED` or `REWORK REQUIRED`.
