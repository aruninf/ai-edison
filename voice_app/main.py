"""FastAPI backend for the AI-Edison Voice-Driven First-Principles R&D Copilot."""

from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from voice_app.tools import (
    REPO_ROOT,
    _discover_simulation_scripts,
    _parse_directions_index,
    generate_falsification_dossier,
    run_physics_sweep,
    search_discovery_vectors,
)

try:
    from google import genai
    from google.genai import types

    GENAI_AVAILABLE = True
except ImportError:
    genai = None  # type: ignore[assignment]
    types = None  # type: ignore[assignment]
    GENAI_AVAILABLE = False


APP_DIR = Path(__file__).resolve().parent
STATIC_DIR = APP_DIR / "static"
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

BANNED_PHRASES = [
    "further research is needed",
    "it remains to be seen",
    "promising",
    "exciting",
    "cutting-edge",
    "paradigm-shifting",
    "game-changer",
    "revolutionary",
    "groundbreaking",
    "delve",
    "tapestry",
    "fascinating",
    "robust",
    "novel approach",
    "in conclusion",
    "at the end of the day",
]


def _load_protocol_system_instruction() -> str:
    """Load SKILL.md and RESEARCH_PROTOCOL.md into the Gemini system instruction."""
    skill_path = REPO_ROOT / "SKILL.md"
    protocol_path = REPO_ROOT / "RESEARCH_PROTOCOL.md"
    skill_text = skill_path.read_text(encoding="utf-8", errors="replace") if skill_path.exists() else ""
    protocol_text = (
        protocol_path.read_text(encoding="utf-8", errors="replace") if protocol_path.exists() else ""
    )

    return f"""You are AI-Edison, a Voice-Driven First-Principles R&D and Falsification Copilot.
You operate strictly inside the rules of SKILL.md and RESEARCH_PROTOCOL.md included below.

MANDATORY VOICE & PROTOCOL RULES:
1. Explicit variable tagging: Tag every physical parameter as [established], [assumed], [hypothesized], or [unknown].
2. Zero banned filler words: NEVER use revolutionary, game-changer, cutting-edge, paradigm-shifting, groundbreaking, promising, exciting, delve, tapestry, fascinating, robust, novel approach, further research is needed, it remains to be seen, in conclusion, or at the end of the day.
3. Falsification-first ordering: Always state the exact killing experimental condition BEFORE describing the mechanism.
4. Conservation laws: Strictly enforce energy, momentum, charge conservation and dS/dt >= 0. Never claim to break fundamental physics.
5. Style: Zero emojis. No em-dashes or en-dashes. Use hyphens, colons, commas, or parentheses.
6. Tools: Always call `search_discovery_vectors` when asked about vectors, mechanisms, or the compendium. Always call `run_physics_sweep` when asked to run or verify an experiment (e.g. EXP-003, EXP-010). Always call `generate_falsification_dossier` when asked to propose a new mechanism.
7. Output format: Keep your spoken answer crisp, technical, and under 140 words at the top, followed by structured details (equations, tagged variables, and falsification criteria) so the console telemetry panel can render them.

=== SKILL.md ===
{skill_text}

=== RESEARCH_PROTOCOL.md ===
{protocol_text}
"""


SYSTEM_INSTRUCTION = _load_protocol_system_instruction()

TOOL_REGISTRY = {
    "search_discovery_vectors": search_discovery_vectors,
    "run_physics_sweep": run_physics_sweep,
    "generate_falsification_dossier": generate_falsification_dossier,
}


def _build_gemini_tools() -> List[Any]:
    """Build Gemini FunctionDeclaration tool definitions."""
    if not GENAI_AVAILABLE or types is None:
        return []
    return [
        types.Tool(
            function_declarations=[
                types.FunctionDeclaration(
                    name="search_discovery_vectors",
                    description=(
                        "Search directions/ and DISCOVERY_COMPENDIUM.md across all cataloged "
                        "first-principles discovery vectors. Returns matching mechanisms, "
                        "governing metrics, falsification statements, and status (live, wounded, dead)."
                    ),
                    parameters=types.Schema(
                        type=types.Type.OBJECT,
                        properties={
                            "query": types.Schema(
                                type=types.Type.STRING,
                                description="Search query, e.g. 'Vector 77', 'thermo-acoustic cooling', or 'mechanical diode'.",
                            )
                        },
                        required=["query"],
                    ),
                ),
                types.FunctionDeclaration(
                    name="run_physics_sweep",
                    description=(
                        "Execute a Python Monte Carlo simulation script in hypotheses/simulations/ "
                        "via subprocess and return structured pass/fail metrics and champion parameters."
                    ),
                    parameters=types.Schema(
                        type=types.Type.OBJECT,
                        properties={
                            "experiment_id": types.Schema(
                                type=types.Type.STRING,
                                description="Experiment identifier such as 'EXP-003', 'EXP-010', 'EXP-012', or 'exp001'.",
                            ),
                            "trials": types.Schema(
                                type=types.Type.INTEGER,
                                description="Number of simulation trials to run (default 1000, max 20000).",
                            ),
                        },
                        required=["experiment_id"],
                    ),
                ),
                types.FunctionDeclaration(
                    name="generate_falsification_dossier",
                    description=(
                        "Generate a structured 16-point first-principles falsification dossier scaffold "
                        "for a proposed physical mechanism, ready for spoken readout."
                    ),
                    parameters=types.Schema(
                        type=types.Type.OBJECT,
                        properties={
                            "problem_statement": types.Schema(
                                type=types.Type.STRING,
                                description="The stripped physical requirement or engineering problem.",
                            )
                        },
                        required=["problem_statement"],
                    ),
                ),
            ]
        )
    ]


def _extract_telemetry(text: str, tool_results: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Extract equations, variable tags, vectors, sweeps, and dossiers for the UI panel."""
    equations = re.findall(r"\$\$([^$]+)\$\$", text)
    if not equations:
        equations = re.findall(r"\$([^$\n]{6,120})\$", text)

    variable_tags: List[Dict[str, str]] = []
    for line in text.splitlines():
        tag_m = re.search(r"\[(established|assumed|hypothesized|unknown)\]", line)
        if tag_m:
            variable_tags.append(
                {
                    "tag": tag_m.group(1),
                    "line": line.strip().lstrip("*- ").strip()[:180],
                }
            )

    vectors: List[Dict[str, Any]] = []
    sweep: Optional[Dict[str, Any]] = None
    dossier: Optional[Dict[str, Any]] = None

    for item in tool_results:
        name = item.get("name")
        res = item.get("result") or {}
        if name == "search_discovery_vectors":
            for m in res.get("matches", []):
                vectors.append(m)
                for eq in m.get("equations", []):
                    if eq not in equations:
                        equations.append(eq)
        elif name == "run_physics_sweep":
            sweep = res
        elif name == "generate_falsification_dossier":
            dossier = res

    return {
        "equations": equations[:8],
        "variable_tags": variable_tags[:16],
        "vectors": vectors[:5],
        "sweep": sweep,
        "dossier": dossier,
    }


def _sanitize_spoken_text(text: str) -> str:
    """Strip markdown syntax for clean Web Speech TTS readout."""
    cleaned = re.sub(r"\$\$[^$]+\$\$", " equation shown in telemetry ", text)
    cleaned = re.sub(r"\$([^$]+)\$", r"\1", cleaned)
    cleaned = re.sub(r"[#*`>_]", "", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned[:900]


def _run_local_tool_fallback(prompt_text: str) -> Dict[str, Any]:
    """Deterministic local fallback when GEMINI_API_KEY is not configured."""
    lower = prompt_text.lower()
    tool_calls: List[Dict[str, Any]] = []
    parts: List[str] = []

    exp_m = re.search(r"\bexp[-_\s]*0*(\d{1,3})\b", lower)
    trials_m = re.search(r"(\d[\d,]*)\s*trials?", lower)
    trials = int(trials_m.group(1).replace(",", "")) if trials_m else 1000

    if exp_m:
        exp_id = f"EXP-{exp_m.group(1).zfill(3)}"
        res = run_physics_sweep(exp_id, trials=trials)
        tool_calls.append({"name": "run_physics_sweep", "args": {"experiment_id": exp_id, "trials": trials}, "result": res})
        if res.get("status") == "ok":
            parts.append(
                f"Falsification-first check on {exp_id}: executed {res['total_trials']} trials in "
                f"{res.get('elapsed_seconds', 0)} seconds. Verdict is {res['verdict']} with "
                f"{res.get('pass_rate_pct', 0)}% viable regimes ({res.get('success_count', 0)} passed)."
            )
        else:
            parts.append(f"Simulation error for {exp_id}: {res.get('error', 'unknown error')}.")
    elif any(k in lower for k in ["propose", "new ", "harvester", "invent", "kills it", "dossier"]):
        res = generate_falsification_dossier(prompt_text)
        tool_calls.append(
            {"name": "generate_falsification_dossier", "args": {"problem_statement": prompt_text}, "result": res}
        )
        vec_res = search_discovery_vectors(prompt_text)
        tool_calls.append({"name": "search_discovery_vectors", "args": {"query": prompt_text}, "result": vec_res})
        parts.append(
            "Falsification-first dossier scaffold generated. Killing condition: mechanism fails if net "
            "condensation flux drops below 0.1 L/(m^2*day) at 20% RH or violates dS/dt >= 0. "
            "Set GEMINI_API_KEY for full live Gemini 2.5 synthesis."
        )
    else:
        res = search_discovery_vectors(prompt_text)
        tool_calls.append({"name": "search_discovery_vectors", "args": {"query": prompt_text}, "result": res})
        matches = res.get("matches", [])
        if matches:
            top = matches[0]
            parts.append(
                f"{top['vector_id']} ({top['title']}) has status {top['status']}. "
                f"Falsification condition: {top.get('falsification_statement', 'See dossier.')[:260]}"
            )
        else:
            parts.append("No matching vector found in directions/ for that query.")

    full_text = "\n\n".join(parts)
    return {
        "mode": "local_tool_fallback",
        "transcript": prompt_text,
        "spoken_response": _sanitize_spoken_text(full_text),
        "full_response": full_text,
        "tool_calls": tool_calls,
        "telemetry": _extract_telemetry(full_text, tool_calls),
        "model": "local-tool-fallback (set GEMINI_API_KEY for Gemini)",
    }


app = FastAPI(
    title="AI-Edison Voice Copilot",
    description="Voice-Driven First-Principles R&D & Falsification Copilot",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.get("/")
async def serve_index() -> FileResponse:
    """Serve the single-file dark-mode R&D voice console."""
    index_path = STATIC_DIR / "index.html"
    if not index_path.exists():
        raise HTTPException(status_code=404, detail="Frontend index.html not found")
    return FileResponse(str(index_path))


@app.get("/api/status")
async def get_status() -> JSONResponse:
    """Health and capability status endpoint."""
    api_key_set = bool(os.getenv("GEMINI_API_KEY", "").strip())
    vectors = _parse_directions_index()
    sims = _discover_simulation_scripts()
    exp_ids = sorted({f"EXP-{k}" for k in sims if len(k) == 3 and k.isdigit()})
    return JSONResponse(
        {
            "status": "ok",
            "model": GEMINI_MODEL,
            "genai_sdk_installed": GENAI_AVAILABLE,
            "gemini_configured": api_key_set,
            "vectors_indexed": len(vectors),
            "simulations_available": exp_ids,
            "protocol_loaded": bool(SYSTEM_INSTRUCTION),
        }
    )


@app.post("/api/voice-turn")
async def voice_turn(
    text: Optional[str] = Form(default=None),
    audio: Optional[UploadFile] = File(default=None),
    history: Optional[str] = Form(default=None),
) -> JSONResponse:
    """Process a voice (audio blob) or text R&D turn via Gemini + repo function calling."""
    prompt_text = (text or "").strip()
    audio_bytes = await audio.read() if audio is not None else b""
    audio_mime = (audio.content_type if audio and audio.content_type else "audio/webm")

    if not prompt_text and not audio_bytes:
        raise HTTPException(status_code=400, detail="Provide either text or audio input.")

    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key or not GENAI_AVAILABLE or genai is None or types is None:
        if not prompt_text:
            raise HTTPException(
                status_code=400,
                detail="Audio transcription requires GEMINI_API_KEY and google-genai SDK.",
            )
        return JSONResponse(_run_local_tool_fallback(prompt_text))

    client = genai.Client(api_key=api_key)
    tools = _build_gemini_tools()

    user_parts: List[Any] = []
    if audio_bytes:
        user_parts.append(types.Part.from_bytes(data=audio_bytes, mime_type=audio_mime))
        user_parts.append(
            types.Part.from_text(
                text=prompt_text
                or "Listen to the researcher's spoken request, call the appropriate repo tools, and respond following SKILL.md and RESEARCH_PROTOCOL.md."
            )
        )
    else:
        user_parts.append(types.Part.from_text(text=prompt_text))

    contents: List[Any] = []
    if history:
        try:
            parsed_hist = json.loads(history)
            for msg in parsed_hist[-6:]:
                role = msg.get("role", "user")
                msg_text = msg.get("text", "")
                if msg_text:
                    contents.append(
                        types.Content(role=role, parts=[types.Part.from_text(text=msg_text)])
                    )
        except json.JSONDecodeError:
            pass

    contents.append(types.Content(role="user", parts=user_parts))

    config = types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION,
        tools=tools,
        temperature=0.2,
    )

    tool_calls_log: List[Dict[str, Any]] = []
    final_text = ""

    for _ in range(5):
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=contents,
            config=config,
        )

        candidate = response.candidates[0] if response.candidates else None
        if candidate and candidate.content:
            contents.append(candidate.content)

        fn_calls = getattr(response, "function_calls", None) or []
        if not fn_calls:
            final_text = getattr(response, "text", "") or ""
            break

        fn_response_parts: List[Any] = []
        for call in fn_calls:
            fn_name = call.name
            fn_args = dict(call.args or {})
            fn_impl = TOOL_REGISTRY.get(fn_name)
            if fn_impl is None:
                result_payload: Dict[str, Any] = {"error": f"Unknown tool: {fn_name}"}
            else:
                result_payload = fn_impl(**fn_args)

            tool_calls_log.append(
                {"name": fn_name, "args": fn_args, "result": result_payload}
            )
            fn_response_parts.append(
                types.Part.from_function_response(
                    name=fn_name,
                    response={"result": result_payload},
                )
            )

        contents.append(types.Content(role="user", parts=fn_response_parts))

    if not final_text and tool_calls_log:
        final_text = "Tool execution completed. Review the Falsification and Telemetry Panel."

    return JSONResponse(
        {
            "mode": "gemini_live",
            "transcript": prompt_text or "[Voice audio processed by Gemini]",
            "spoken_response": _sanitize_spoken_text(final_text),
            "full_response": final_text,
            "tool_calls": tool_calls_log,
            "telemetry": _extract_telemetry(final_text, tool_calls_log),
            "model": GEMINI_MODEL,
        }
    )
