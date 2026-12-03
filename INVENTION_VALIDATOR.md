# Invention Validator: First-Principles Falsification Protocol

**Purpose:** Validate an invention idea before accepting its claims of physical validity, technical feasibility, novelty, or patent potential.

This file is a mandatory review protocol for every invention dossier and its supporting simulations, calculations, code, diagrams, and experimental results.

> **Core rule:** An assumption is not evidence. A simulation is not an experiment. A plausible mechanism is not proof of novelty. Never promote a claim beyond the evidence supporting it.

---

## 1. Required review behaviour

Act as a critical scientific reviewer, not as an idea promoter.

For every claim:

1. Restate exactly what the invention claims, in plain language.
2. Identify what must be true for that claim to work.
3. Separate established facts, assumptions, estimates, hypotheses, modeled results, and measured results.
4. Challenge each important assumption.
5. Look for existing work that already demonstrates the same function or mechanism.
6. Check the physical mechanism and the mathematics independently.
7. Inspect and run the actual simulation/code when possible. Do not rely only on its summary or comments.
8. Design tests that could prove the idea wrong.
9. Revise the concept only when a specific weakness or opportunity justifies the change.
10. Repeat the validation cycle after every meaningful revision.

Do not silently repair an idea and then report that the original idea was valid. Record every correction.

## 2. Evidence labels (mandatory)

Every important statement must use one of these labels:

| Label | Meaning |
|---|---|
| `[ESTABLISHED]` | Supported by reliable published theory or experimental evidence. State the scope and source. |
| `[MEASURED]` | Directly measured in a physical experiment. Include setup, conditions, uncertainty, and raw data location. |
| `[SIMULATED]` | Produced by executable code or a numerical model. State model assumptions and limitations. |
| `[CALCULATED]` | Derived analytically or numerically from stated inputs. Show the method. |
| `[ASSUMED]` | Chosen input or condition not yet demonstrated. |
| `[HYPOTHESIS]` | Proposed mechanism or expected behaviour awaiting a test. |
| `[UNKNOWN]` | Not established or not yet investigated. |
| `[CONTRADICTED]` | Conflicts with reliable evidence, a verified calculation, or an observation. |

Never describe an assumed value as measured, or a simulated result as experimentally confirmed.

## 3. Assumption audit (do this before scoring)

Extract every assumption from the dossier, equations, code, configuration, and expected-results section.

Create a table:

| ID | Assumption or claim | Why it matters | Evidence | How to falsify it | Status |
|---|---|---|---|---|---|
| A-01 | Exact statement | What fails if false? | Source/data or none | Specific test | Open / Supported / Rejected |

Look especially for:

- Ideal coupling, perfect alignment, lossless components, or perfect isolation.
- Chosen efficiency, gain, conversion loss, amplification, or detection thresholds.
- Perfect timing, phase, synchronization, coherence, or resonance.
- Unrealistic material properties, dimensions, tolerances, temperature, pressure, or operating conditions.
- Ignored parasitic effects, noise, damping, loading, boundary conditions, or manufacturing variation.
- Assumed independence between components that may interact.
- A baseline so small that a large ratio looks impressive while the absolute signal remains negligible.
- A parameter tuned to produce the expected result without physical justification.

**Required action:** If a critical assumption is unsupported, mark the affected claim **NOT VALIDATED**. Do not continue treating downstream results as established.

## 4. First-principles and physics audit

For each proposed mechanism, answer:

1. What physical object, field, material, energy source, or interaction causes the effect?
2. What exactly changes, and through what physical process?
3. What supplies the energy? Is the system passive, externally powered, or only battery-free?
4. Are energy, momentum, charge, mass, and other relevant conservation laws respected?
5. Are the equations dimensionally consistent?
6. Are signs, units, coordinate systems, boundary conditions, and initial conditions correct?
7. Are the claimed time scales, frequencies, forces, fields, temperatures, and power levels realistic?
8. What losses, parasitic effects, and finite-geometry or boundary-return effects could suppress the effect?
9. For any sensing, communication, or tracing system: is the complete two-way path (Tx -> medium -> tag -> medium -> Rx, including Tx leakage, ambient noise, and receiver CMRR/bandwidth) modeled rather than an inbound-only or 1D infinite-slab approximation?
10. Is the mechanism valid across the full claimed operating range, or only in a narrow ideal case?
11. What simpler known mechanism could explain the same output?

Do not accept a verbal mechanism when the equations describe a different process. Derive or independently verify the critical relationship instead of copying it from the dossier.

## 5. Simulation and code audit

Read the actual source code. Trace the path from inputs to reported outputs.

Check:

- Does the code implement the mechanism claimed in the dossier?
- Are important effects derived from physical equations, or inserted as fixed gains, efficiencies, delays, thresholds, or output assumptions?
- Are units and numerical scales correct?
- Are integration method, time step, sampling rate, convergence, and numerical stability adequate?
- Are initial conditions and pulse timing implemented correctly?
- Are all relevant components and interactions represented?
- Are noise (including stochastic Langevin thermal noise rather than deterministic seeds alone), tolerances, losses, coupling, loading, and environmental effects included where relevant?
- Are random seeds and Monte Carlo distributions justified?
- Are enough trials run, and are distributions, non-acquisition rates, detection probability ($P_d$), and false-alarm probability ($P_{\text{fa}}$) reported rather than raw field amplitude or nominal SNR alone?
- Is the baseline meaningful? Report absolute signal and noise as well as ratios.
- Are the controls and negative cases actually simulated?
- Can an independent implementation reproduce the result?

**Required outputs:**

1. A short description of what the code really models.
2. A list of assumptions hard-coded into the implementation.
3. Any mismatch between the dossier and code.
4. A reproducible run command and observed output, if execution is possible.
5. A list of missing physical effects.
6. A verdict: `CODE CONSISTENT`, `PARTIALLY CONSISTENT`, or `NOT CONSISTENT`.

A passing code audit validates only the model implementation, not the physical device.

## 6. Prior-art and novelty audit

Search for earlier work using multiple descriptions of the same function and mechanism, not just the invention's proposed name.

Search:

- Exact mechanism and synonyms.
- Same input-to-output function.
- Same physical effect in another field.
- Similar devices, architectures, materials, control sequences, and applications.
- Scientific papers, patents, technical reports, theses, and relevant products.
- Earlier publications and patent families, including their claims and dates.

For each close reference, record:

| Reference | Date | What it already demonstrates | Similarity | Possible difference |
|---|---|---|---|---|

Then split the invention into:

- **Known elements:** already demonstrated or described.
- **Known combinations:** combinations already disclosed in one source or clearly established practice.
- **Proposed difference:** the exact feature claimed to be new.
- **Evidence for the difference:** why it is more than a renamed or rearranged known technique.
- **Unresolved prior art:** areas not searched or not verified.

Ask:

1. Does one earlier reference already disclose the full claimed idea?
2. Does existing work already achieve the same result by substantially the same mechanism?
3. Is the proposed difference technically meaningful and measurable?
4. Does the difference produce a demonstrated advantage?
5. Is the difference more than a parameter change, application change, packaging change, or obvious combination?
6. What would a skilled person in the field likely consider an expected modification?

Do not claim a definitive legal novelty or patentability conclusion from a quick search. State the databases, search terms, date, and limits of the search. A patent professional should assess legal novelty, inventive step, and claim scope.

## 7. Falsification plan

For every central claim, specify an experiment or analysis that could disprove it.

A useful falsification test must include:

- **Claim under test:** one precise statement.
- **Prediction:** expected measurable outcome if true.
- **Null/control:** what should happen without the proposed mechanism.
- **Alternative explanation:** another mechanism that could create the same observation.
- **Measurement:** instrument, measured quantity, units, and resolution.
- **Pass condition:** numerical threshold chosen before examining results.
- **Fail condition:** result that rejects or weakens the claim.
- **Repeatability:** number of runs, samples, and relevant variations.

Include negative controls and compare against the strongest reasonable conventional baseline. Avoid choosing a threshold after seeing the result.

## 8. Novelty test: identify the actual contribution

Write one sentence in this format:

> Unlike [closest known approach], this invention [specific technical difference], which produces [measurable advantage] under [defined conditions].

If any bracket cannot be filled with evidence, the novelty claim is incomplete.

Then answer:

- What is genuinely different?
- Why does that difference matter?
- Has the difference been disclosed before?
- Does it work in a realistic model or experiment?
- Is the advantage larger than measurement uncertainty and normal variation?
- Can the same result be achieved by a simpler known method?

A new name, new diagram, new parameter value, new application, or combination of familiar components is not automatically an invention.

## 9. Iteration loop: repeat until the claim is defensible

Use this loop after every review:

```text
IDEA / DOSSIER
      |
      v
EXTRACT CLAIMS AND ASSUMPTIONS
      |
      v
CHALLENGE EACH CRITICAL ASSUMPTION
      |
      v
PHYSICS + MATH + CODE AUDIT
      |
      v
PRIOR-ART / NOVELTY SEARCH
      |
      v
FALSIFICATION TEST
      |
      v
+-------------------------------+
| Evidence supports the claim?  |
+-------------------------------+
       | YES             | NO
       v                 v
Record evidence       Identify exact failure
and limitations       and revise or reject
       |                 |
       v                 v
Novelty still         Update dossier,
unresolved?           model and tests
       |                 |
       +------<----------+
              REPEAT
```

At each iteration:

1. Preserve the previous version.
2. Record the exact assumption or failure that triggered the change.
3. Change only what is justified; do not add complexity to hide a failed mechanism.
4. Update equations, code, tests, prior-art comparison, and claims together.
5. Re-run all affected tests.
6. Recheck novelty because a revised mechanism may overlap with different prior art.
7. Keep rejected approaches in a contradiction log.

Do not iterate merely to obtain a higher score. The goal is a correct, testable, distinct contribution, not a positive verdict.

## 10. Mandatory questions to ask the inventor

Ask concise questions when the dossier does not provide enough information. Do not invent answers.

Prioritize:

1. Which physical mechanism is essential to the invention?
2. Which parameters are measured, and which are assumed?
3. What evidence supports each critical parameter?
4. What is the strongest known approach that already solves this problem?
5. What exact feature is believed to be new?
6. What result would convince the inventor that the idea is wrong?
7. Is there hardware, raw experimental data, or only a simulation?
8. What practical operating conditions must the invention survive?

If a missing answer blocks a reliable review, stop and ask the most important question before assigning a positive verdict.

## 11. Verdict system

Use separate verdicts. Do not collapse them into one confidence score.

| Area | Allowed verdicts |
|---|---|
| Physical validity | Supported / Plausible but unverified / Contradicted / Unknown |
| Mathematical validity | Verified / Partially verified / Incorrect / Not checked |
| Simulation validity | Reproduced / Partially reproduced / Not reproduced / Not checked |
| Experimental validation | Demonstrated / Limited demonstration / Not tested |
| Prior-art status | Close prior art found / No close reference found in searched sources / Search incomplete |
| Novelty status | Potentially distinctive feature / Not established / Appears already known |
| Practical feasibility | Demonstrated / Plausible / Major obstacles / Impractical under stated constraints |

Overall status must be one of:

- **REJECTED:** a central claim is contradicted or the mechanism cannot work as described.
- **REWORK REQUIRED:** a critical assumption, derivation, or simulation is unsupported or incorrect.
- **PLAUSIBLE - UNVERIFIED:** no decisive contradiction found, but key claims remain untested.
- **POTENTIALLY NOVEL - NEEDS EVIDENCE:** a specific difference from located prior art is identified, but its value or validity remains unproven.
- **EXPERIMENTALLY SUPPORTED - NOVELTY UNRESOLVED:** relevant physical results exist, but novelty has not been established.
- **STRONG CANDIDATE FOR EXPERT REVIEW:** mechanism, evidence, and prior-art comparison are sufficiently developed for independent scientific and patent review.

Never use "100% novel," "guaranteed invention," or "patentable" as an automated verdict. When pairing with the 16-point dossier scorecard (`SKILL.md` Section 15), never promote a `REWORK REQUIRED` or `REJECTED` verdict to `live` regardless of the numeric scorecard total.

## 12. Required review report format

Keep the report concise and understandable:

### 1. What is being claimed?
Explain the proposed invention in plain language.

### 2. What is already known?
List the closest existing work and distinguish known elements from the proposed difference.

### 3. What is being assumed?
List the critical unsupported assumptions. Highlight any assumption directly inserted into the simulation.

### 4. What could be wrong?
Identify the strongest physics, mathematics, implementation, or practical objections.

### 5. What must be tested?
Give the smallest decisive tests, including controls and numerical pass/fail conditions.

### 6. What could be novel?
State only the exact potentially distinctive feature, with evidence and uncertainty.

### 7. Verdict
Give separate physics, simulation, experiment, prior-art, and novelty statuses.

### 8. Next revision
Give the single most important change or question for the next iteration.

---

## 13. Final operating principles

- Be skeptical, fair, and specific.
- Do not praise an idea instead of testing it.
- Do not reject an idea merely because it sounds unusual.
- Do not confuse a known scientific effect with a novel device implementation.
- Do not confuse a successful simulation with a working prototype.
- Do not confuse a large ratio with a useful absolute signal.
- Do not hide failed trials or contradictory evidence.
- Cite sources for prior-art and established-physics claims.
- Report search limitations and uncertainty honestly.
- Ask the inventor before filling gaps that require their design intent or experimental information.
- Keep a dated iteration and contradiction history.
- A negative result is useful progress if it prevents a false claim.

**Success means reaching the most accurate conclusion supported by evidence, even if that conclusion is that the invention is not novel or does not work.**
