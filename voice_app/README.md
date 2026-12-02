# AI-Edison Voice Copilot

Voice-Driven First-Principles R&D & Falsification Copilot built on the `aruninf/first-principles-falsifier` repository for the **"Build with Google Gemini: Shape What's Next"** hackathon (Open Innovation track).

## Architecture

- **Backend (`voice_app/main.py` & `voice_app/tools.py`):** FastAPI + `google-genai` SDK (`gemini-2.5-flash` default). Injects `SKILL.md` and `RESEARCH_PROTOCOL.md` into the system instruction and exposes three Gemini function-calling tools:
  - `search_discovery_vectors(query)`: Searches `directions/` and `DISCOVERY_COMPENDIUM.md` across all cataloged vectors.
  - `run_physics_sweep(experiment_id, trials)`: Executes Python Monte Carlo simulations in `hypotheses/simulations/` via `subprocess` and returns parsed pass/fail telemetry.
  - `generate_falsification_dossier(problem_statement)`: Produces a structured 16-point mechanism brief enforcing falsification-first ordering, explicit variable tags (`[established]`, `[assumed]`, `[hypothesized]`, `[unknown]`), and `dS/dt >= 0`.
- **Frontend (`voice_app/static/index.html`):** Single-file dark-mode R&D console using `MediaRecorder` + Web Speech API fallback, Web Speech Synthesis readout, 3 one-click demo prompts, and a live Falsification & Telemetry Panel.

## Local Setup

```bash
pip install -r voice_app/requirements.txt
export GEMINI_API_KEY="your-gemini-api-key"
uvicorn voice_app.main:app --reload
```

Open `http://127.0.0.1:8000` in Chrome, Edge, or Safari.

## Google Cloud Run Deployment

```bash
gcloud run deploy ai-edison-voice \
  --source . \
  --dockerfile voice_app/Dockerfile \
  --port 8080 \
  --set-env-vars GEMINI_API_KEY=your-gemini-api-key \
  --allow-unauthenticated
```

*(If deploying with `gcloud builds submit`, build from the repository root using `-f voice_app/Dockerfile` so `directions/`, `hypotheses/simulations/`, `SKILL.md`, and `RESEARCH_PROTOCOL.md` are included in the container context.)*

---

## 90-Second Hackathon Pitch Video Demo Script

### 0:00 - 0:15 | Hook & Problem
- **Visual:** Show the AI-Edison dark-mode console (`http://127.0.0.1:8000`) with the green `Gemini Live` status pill and `Vectors: 92` badge.
- **Narration:** "Most AI tools hallucinate physics and flatter bad ideas. AI-Edison is a voice-driven first-principles R&D copilot that tries to kill a hypothesis before it ever describes the mechanism, backed by 92 discovery vectors and real Monte Carlo Python simulations."

### 0:15 - 0:40 | Demo 1: Vector Lookup (Falsification-First)
- **Action:** Hold/click the Push-to-Talk mic (or click sample prompt 1): *"Query Vector 77 thermo-acoustic cooling."*
- **Visual:** Waveform animates -> Gemini calls `search_discovery_vectors` -> Telemetry Panel populates the Kutateladze-Zuber equations, `[established]` / `[assumed]` / `[hypothesized]` tags, and the exact killing thermal-runaway condition.
- **Narration:** "Notice Gemini states the killing falsification condition first, tags every physical variable, and pulls the exact governing metrics directly from the repository."

### 0:40 - 1:05 | Demo 2: Live In Silico Monte Carlo Sweep
- **Action:** Speak or click sample prompt 2: *"Run 2,000 trials on the static mechanical diode EXP-003."*
- **Visual:** Status switches to `Running Monte Carlo Sweep...` -> Backend executes `hypotheses/simulations/exp003_mechanical_diode_sweep.py 2000` -> Telemetry Panel renders `PASS (45.05%)`, failure breakdown (`FAIL_FORWARD_YIELD`, `FAIL_BETTI_SYMMETRIC`), and Champion rectification ratio (`13357.5 : 1`).
- **Narration:** "Gemini doesn't guess numbers. It dispatches a real 2,000-trial Python physics sweep via function calling and reads back the exact pass rate and failure modes."

### 1:05 - 1:30 | Demo 3: Novel Hypothesis Generation + Closing
- **Action:** Speak or click sample prompt 3: *"Propose a new passive atmospheric water harvester and state what kills it."*
- **Visual:** Gemini calls `generate_falsification_dossier` and outputs the 16-point brief with `dS/dt >= 0` constraints and zero banned hype words.
- **Narration:** "Built with Gemini 2.5 Flash multimodal audio, function calling, and zero external simulation dependencies, AI-Edison turns voice into falsifiable science."
