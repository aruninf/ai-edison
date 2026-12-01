"""Repository-connected tools for the AI-Edison Voice Copilot.

Connects Gemini function calling directly to:
1. directions/ and DISCOVERY_COMPENDIUM.md (search_discovery_vectors)
2. hypotheses/simulations/exp*.py (run_physics_sweep)
3. 16-point falsification dossier generator (generate_falsification_dossier)
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

REPO_ROOT = Path(__file__).resolve().parent.parent
DIRECTIONS_DIR = REPO_ROOT / "directions"
COMPENDIUM_PATH = REPO_ROOT / "DISCOVERY_COMPENDIUM.md"
SIMULATIONS_DIR = REPO_ROOT / "hypotheses" / "simulations"


def _discover_simulation_scripts() -> Dict[str, Path]:
    """Map normalized experiment IDs (e.g. 'EXP-003', '003', '3') to script paths."""
    mapping: Dict[str, Path] = {}
    if not SIMULATIONS_DIR.exists():
        return mapping
    for path in sorted(SIMULATIONS_DIR.glob("exp*.py")):
        match = re.match(r"exp(\d+)_", path.name)
        if match:
            num_str = match.group(1)
            num_int = str(int(num_str))
            mapping[f"EXP-{num_str}"] = path
            mapping[f"exp{num_str}"] = path
            mapping[num_str] = path
            mapping[num_int] = path
            mapping[path.stem] = path
    return mapping


def _parse_directions_index() -> List[Dict[str, Any]]:
    """Parse directions/README.md table rows for all cataloged vectors."""
    readme = DIRECTIONS_DIR / "README.md"
    if not readme.exists():
        return []
    entries: List[Dict[str, Any]] = []
    text = readme.read_text(encoding="utf-8", errors="replace")
    row_re = re.compile(
        r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*\[([^\]]+)\]\(([^)]+)\)\s*\|"
    )
    for line in text.splitlines():
        m = row_re.match(line.strip())
        if m:
            vec_num = m.group(1).strip().zfill(2)
            title = m.group(2).strip()
            core = m.group(3).strip()
            status = m.group(4).strip()
            rel_file = m.group(6).strip().lstrip("./")
            entries.append(
                {
                    "vector_id": f"Vector {vec_num}",
                    "number": int(vec_num),
                    "title": title,
                    "core_principle": core,
                    "status": status,
                    "file": f"directions/{rel_file}",
                }
            )
    return entries


def _extract_dossier_details(file_path: Path) -> Dict[str, Any]:
    """Extract status, confidence, falsification statement, and equations from a dossier."""
    if not file_path.exists():
        return {}
    text = file_path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()

    status = ""
    confidence = ""
    falsification = ""
    in_falsification = False
    falsif_lines: List[str] = []

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("**Status:**"):
            status = stripped.replace("**Status:**", "").strip()
        elif stripped.startswith("**Confidence:**"):
            confidence = stripped.replace("**Confidence:**", "").strip()
        elif re.match(r"^##\s+3\.\s+Falsification", stripped, re.IGNORECASE):
            in_falsification = True
            continue
        elif in_falsification and stripped.startswith("## "):
            in_falsification = False
        elif in_falsification and stripped:
            falsif_lines.append(stripped)

    if falsif_lines:
        falsification = " ".join(falsif_lines)[:600]

    # Extract LaTeX equations and variable tags
    equations = re.findall(r"\$\$([^$]+)\$\$", text)
    if not equations:
        equations = re.findall(r"\$([^$\n]{8,120})\$", text)
    tags_found = sorted(
        set(re.findall(r"\[(established|assumed|hypothesized|unknown|derived)\]", text))
    )

    return {
        "dossier_status": status,
        "confidence": confidence,
        "falsification_statement": falsification,
        "equations": [eq.strip() for eq in equations[:4]],
        "variable_tags": tags_found,
    }


def search_discovery_vectors(query: str) -> Dict[str, Any]:
    """Search directions/ and DISCOVERY_COMPENDIUM.md across all cataloged vectors.

    Returns matching mechanisms, governing metrics, status (live/wounded/dead),
    and falsification statements.
    """
    q = (query or "").strip()
    if not q:
        return {"query": q, "total_matches": 0, "matches": []}

    q_lower = q.lower()
    tokens = [t for t in re.split(r"[^a-z0-9]+", q_lower) if len(t) >= 2]
    num_match = re.search(r"\b(?:vector\s*)?0*(\d{1,2})\b", q_lower)
    target_num = int(num_match.group(1)) if num_match else None

    index_entries = _parse_directions_index()
    scored: List[tuple[int, Dict[str, Any]]] = []

    for entry in index_entries:
        score = 0
        if target_num is not None and entry["number"] == target_num:
            score += 100
        haystack = f"{entry['vector_id']} {entry['title']} {entry['core_principle']} {entry['status']}".lower()
        if q_lower in haystack:
            score += 40
        for tok in tokens:
            if tok in haystack:
                score += 10

        dossier_path = REPO_ROOT / entry["file"]
        if dossier_path.exists():
            body = dossier_path.read_text(encoding="utf-8", errors="replace").lower()
            for tok in tokens:
                if tok in body:
                    score += 3

        if score > 0:
            details = _extract_dossier_details(dossier_path)
            merged = {**entry, **details, "relevance_score": score}
            scored.append((score, merged))

    scored.sort(key=lambda item: item[0], reverse=True)
    top_matches = [item[1] for item in scored[:5]]

    # Also search DISCOVERY_COMPENDIUM.md for matching sections
    compendium_hits: List[str] = []
    if COMPENDIUM_PATH.exists():
        comp_text = COMPENDIUM_PATH.read_text(encoding="utf-8", errors="replace")
        sections = re.split(r"\n(?=## \d+\.)", comp_text)
        for sec in sections:
            sec_lower = sec.lower()
            if any(tok in sec_lower for tok in tokens):
                first_line = sec.splitlines()[0].strip() if sec.splitlines() else ""
                if first_line.startswith("## "):
                    compendium_hits.append(first_line.lstrip("# ").strip())

    return {
        "query": q,
        "total_vectors_indexed": len(index_entries),
        "total_matches": len(scored),
        "matches": top_matches,
        "compendium_sections": compendium_hits[:5],
    }


def _parse_simulation_output(stdout: str, requested_trials: int) -> Dict[str, Any]:
    """Parse numerical pass/fail metrics and champion parameters from simulation stdout."""
    lines = stdout.splitlines()
    total_trials = requested_trials
    elapsed_s: Optional[float] = None
    success_count: Optional[int] = None
    pass_rate_pct: Optional[float] = None
    failures: Dict[str, Dict[str, Any]] = {}
    champion: Dict[str, str] = {}

    for line in lines:
        s = line.strip()
        m_trials = re.search(r"Total(?: Virtual)? Trials(?: Executed)?:\s*([\d,]+)", s)
        if m_trials:
            total_trials = int(m_trials.group(1).replace(",", ""))

        m_elapsed = re.search(r"(?:Elapsed|Computation Time|complete in)\s*:?\s*([\d.]+)\s*s", s)
        if m_elapsed:
            elapsed_s = float(m_elapsed.group(1))

        m_succ = re.search(
            r"(?:Successful [^:]+|Viable regimes)\s*:\s*([\d,]+)\s*(?:/\s*[\d,]+\s*)?\(([\d.]+)%\)",
            s,
        )
        if m_succ:
            success_count = int(m_succ.group(1).replace(",", ""))
            pass_rate_pct = float(m_succ.group(2))

        m_succ_tag = re.match(r"^SUCCESS_[A-Z0-9_]+\s*:\s*([\d,]+)\s*\(\s*([\d.]+)%\)", s)
        if m_succ_tag:
            success_count = int(m_succ_tag.group(1).replace(",", ""))
            pass_rate_pct = float(m_succ_tag.group(2))

        m_fail = re.match(
            r"^(?:\*\s+)?((?:FAIL_|Falsified\s*-\s*)[^:]+?)\s*:\s*([\d,]+)\s*\(\s*([\d.]+)%\)",
            s,
        )
        if m_fail:
            key = m_fail.group(1).strip()
            failures[key] = {
                "count": int(m_fail.group(2).replace(",", "")),
                "pct": float(m_fail.group(3)),
            }

        m_kv = re.match(r"^(?:\*\s+)?([A-Za-z0-9 ()/_.-]{3,40})\s*:\s*(.+)$", s)
        if m_kv and not s.startswith("FAIL_") and not s.startswith("SUCCESS_"):
            k = m_kv.group(1).strip()
            v = m_kv.group(2).strip()
            if k not in ("Total Trials", "Computation Time", "Falsification / Failure Breakdown"):
                if any(ch.isdigit() for ch in v):
                    champion[k] = v

    if pass_rate_pct is None and success_count is not None and total_trials > 0:
        pass_rate_pct = round(100.0 * success_count / total_trials, 2)

    verdict = "UNKNOWN"
    if pass_rate_pct is not None:
        if pass_rate_pct >= 10.0:
            verdict = "PASS"
        elif pass_rate_pct > 0.0:
            verdict = "MARGINAL"
        else:
            verdict = "FAIL"

    return {
        "total_trials": total_trials,
        "elapsed_seconds": elapsed_s,
        "success_count": success_count,
        "pass_rate_pct": pass_rate_pct,
        "verdict": verdict,
        "failure_breakdown": failures,
        "champion_metrics": dict(list(champion.items())[:12]),
    }


def run_physics_sweep(experiment_id: str, trials: int = 1000) -> Dict[str, Any]:
    """Execute a Python simulation script in hypotheses/simulations/ and parse metrics."""
    scripts = _discover_simulation_scripts()
    raw_id = (experiment_id or "").strip()

    # Normalize inputs like "EXP-20261117-003", "EXP-003", "exp003", "3"
    script_path = scripts.get(raw_id) or scripts.get(raw_id.upper()) or scripts.get(raw_id.lower())
    if script_path is None:
        num_m = re.search(r"(\d{1,3})$", raw_id)
        if num_m:
            num_padded = num_m.group(1).zfill(3)
            script_path = scripts.get(num_padded) or scripts.get(str(int(num_padded)))

    if script_path is None or not script_path.exists():
        available = sorted({f"EXP-{k}" for k in scripts if len(k) == 3 and k.isdigit()})
        return {
            "status": "error",
            "error": f"Experiment '{experiment_id}' not found.",
            "available_experiments": available,
        }

    clamped_trials = max(100, min(int(trials or 1000), 20000))
    proc = subprocess.run(
        [sys.executable, str(script_path), str(clamped_trials)],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        timeout=30,
    )

    if proc.returncode != 0:
        return {
            "status": "error",
            "experiment_id": raw_id,
            "script": script_path.name,
            "returncode": proc.returncode,
            "stderr": proc.stderr[-1000:],
        }

    parsed = _parse_simulation_output(proc.stdout, clamped_trials)
    return {
        "status": "ok",
        "experiment_id": raw_id.upper(),
        "script": str(script_path.relative_to(REPO_ROOT)),
        **parsed,
        "raw_output": proc.stdout[:3500],
    }


def generate_falsification_dossier(problem_statement: str) -> Dict[str, Any]:
    """Return the canonical 16-point falsification dossier scaffold for spoken readout."""
    problem = (problem_statement or "").strip()
    return {
        "status": "scaffold_ready",
        "problem_statement": problem,
        "protocol_locks": {
            "variable_tags": ["[established]", "[assumed]", "[hypothesized]", "[unknown]"],
            "banned_phrases": [
                "revolutionary",
                "game-changer",
                "cutting-edge",
                "paradigm-shifting",
                "groundbreaking",
                "promising",
                "exciting",
                "further research is needed",
                "it remains to be seen",
                "novel approach",
                "robust",
            ],
            "thermodynamic_law": "dS/dt >= 0 and strict energy/momentum/charge conservation",
            "ordering_rule": "State the killing falsification condition BEFORE describing the mechanism.",
        },
        "canonical_16_points": [
            "1. Name",
            "2. Fundamental problem",
            "3. Falsification statement (stated BEFORE mechanism)",
            "4. Hypothesis",
            "5. Why convention is insufficient here",
            "6. Mechanism (every variable tagged [established]/[assumed]/[hypothesized]/[unknown])",
            "7. Mathematical model (dimensions checked)",
            "8. Physical constraints (conservation, bounds, dS/dt >= 0)",
            "9. Contradiction ledger",
            "10. Experiment (instruments, tolerances, controls, null result)",
            "11. Expected observations (success branch and failure branch)",
            "12. Magnitudes",
            "13. Applications (nearest-term and long-horizon)",
            "14. Unresolved questions",
            "15. Score card (6 integers 0-5, total, confidence % with one-line basis)",
            "16. Status (live / wounded / dead, with killing blow if dead)",
        ],
    }
