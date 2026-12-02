#!/usr/bin/env python3
"""
Export First-Principles Falsifier dossiers and experiments into a Hugging Face
Datasets-compatible directory (hf_dataset/) using only the Python standard library.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIRECTIONS_DIR = ROOT / "directions"
HYPOTHESES_DIR = ROOT / "hypotheses"
SIMULATIONS_DIR = HYPOTHESES_DIR / "simulations"
OUT_DIR = ROOT / "hf_dataset"
DATA_DIR = OUT_DIR / "data"

STATUS_RE = re.compile(
    r"^\*\*Status:\*\*\s*`?([a-zA-Z0-9_-]+)`?", re.MULTILINE | re.IGNORECASE
)
EXP_STATUS_RE = re.compile(
    r"^\*\s+\*\*Status:\*\*\s*`?([^\n*`]+)`?", re.MULTILINE | re.IGNORECASE
)
CONFIDENCE_RE = re.compile(
    r"\*\*Confidence:\*\*\s*(\d{1,3})\s*%", re.IGNORECASE
)
SIM_LINK_RE = re.compile(r"(exp\d{3}_[a-zA-Z0-9_]+\.py)")
H1_RE = re.compile(r"^#\s+(.+)$", re.MULTILINE)
H2_RE = re.compile(r"^##\s+(.+)$", re.MULTILINE)


def parse_sections(text: str) -> dict[str, str]:
    """Split markdown body by level-2 headings into a mapping."""
    matches = list(H2_RE.finditer(text))
    sections: dict[str, str] = {}
    for idx, match in enumerate(matches):
        heading = match.group(1).strip()
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        sections[heading] = text[start:end].strip()
    return sections


def extract_status(text: str, filename: str) -> str:
    """Extract normalized status label from dossier or experiment markdown."""
    m = STATUS_RE.search(text) or EXP_STATUS_RE.search(text)
    if m:
        return m.group(1).strip().lower()
    if "-dead" in filename.lower():
        return "dead"
    return "unspecified"


def extract_confidence(text: str) -> int | None:
    """Extract integer confidence percentage if present."""
    m = CONFIDENCE_RE.search(text)
    if m:
        val = int(m.group(1))
        if 0 <= val <= 100:
            return val
    return None


def extract_simulations(text: str) -> tuple[list[str], dict[str, str]]:
    """Find referenced simulation scripts and load their Python source."""
    scripts = sorted(set(SIM_LINK_RE.findall(text)))
    code_map: dict[str, str] = {}
    for script_name in scripts:
        script_path = SIMULATIONS_DIR / script_name
        if script_path.exists():
            code_map[script_name] = script_path.read_text(encoding="utf-8")
    return scripts, code_map


def build_record(path: Path, record_type: str) -> dict:
    """Build a structured JSON-serializable record from a markdown file."""
    text = path.read_text(encoding="utf-8")
    h1_match = H1_RE.search(text)
    title = h1_match.group(1).strip() if h1_match else path.stem
    sections = parse_sections(text)
    sim_scripts, sim_code = extract_simulations(text)

    return {
        "id": path.stem,
        "record_type": record_type,
        "source_path": path.relative_to(ROOT).as_posix(),
        "title": title,
        "status": extract_status(text, path.name),
        "confidence_pct": extract_confidence(text),
        "section_titles": list(sections.keys()),
        "sections": sections,
        "simulation_scripts": sim_scripts,
        "simulation_code": sim_code,
        "full_markdown": text,
    }


def write_jsonl(path: Path, records: list[dict]) -> None:
    """Write records to a UTF-8 JSONL file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for rec in records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def write_dataset_card(
    path: Path, dossier_count: int, experiment_count: int
) -> None:
    """Write a Hugging Face Dataset Card (README.md) with YAML metadata."""
    card = f"""---
license: mit
language:
  - en
task_categories:
  - text-generation
  - text-classification
  - question-answering
tags:
  - first-principles
  - physics
  - falsification
  - popperian-falsification
  - scientific-discovery
  - metamaterials
  - thermodynamics
pretty_name: First-Principles Falsifier
size_categories:
  - n<1K
configs:
  - config_name: dossiers
    data_files:
      - split: train
        path: data/dossiers.jsonl
  - config_name: experiments
    data_files:
      - split: train
        path: data/experiments.jsonl
---

# First-Principles Falsifier Dataset

A structured corpus of **{dossier_count} first-principles discovery dossiers** and **{experiment_count} formal experiment specifications** (with embedded pure-Python Monte Carlo simulation code) exported from [aruninf/first-principles-falsifier](https://github.com/aruninf/first-principles-falsifier).

## Dataset Structure

* **`dossiers` (`data/dossiers.jsonl`):** Discovery vectors covering stripped physical requirements, falsification-first conditions, tagged variables (`[established]`, `[assumed]`, `[hypothesized]`, `[unknown]`), governing equations with dimensional checks, contradiction ledgers, and `live` / `wounded` / `dead` status labels.
* **`experiments` (`data/experiments.jsonl`):** Formal experiment specifications (`EXP-*.md`) paired with their pure-Python standard-library 10,000-trial simulation sweeps (`hypotheses/simulations/exp*.py`).

## Intended Uses

1. **Benchmarking AI Scientist & Falsification Agents:** Evaluate whether LLM agents can detect conservation-law violations, design single-factor falsification experiments, and distinguish `live` from `dead` hypotheses.
2. **Reasoning & Alignment Training:** High-signal examples of falsification-first scientific reasoning and negative-result (dead hypothesis) preservation.

## Related Work

Inspired by Popperian automated falsification frameworks such as Liu et al. (2024), *"AIGS: Generating Science from AI-Powered Automated Falsification"* ([arXiv:2411.11910](https://arxiv.org/abs/2411.11910)).

## Citation

```bibtex
@software{{kumar2026discovery,
  author = {{Kumar, Arun}},
  title = {{First-Principles Falsifier: An AI-Assisted Scientific Discovery Framework}},
  url = {{https://github.com/aruninf/first-principles-falsifier}},
  year = {{2026}}
}}
```
"""
    path.write_text(card, encoding="utf-8")


def main() -> None:
    direction_files = sorted(
        p for p in DIRECTIONS_DIR.glob("*.md") if p.name != "README.md"
    )
    experiment_files = sorted(HYPOTHESES_DIR.glob("EXP-*.md"))

    dossiers = [build_record(p, "direction") for p in direction_files]
    experiments = [build_record(p, "experiment") for p in experiment_files]

    dossiers_path = DATA_DIR / "dossiers.jsonl"
    experiments_path = DATA_DIR / "experiments.jsonl"
    card_path = OUT_DIR / "README.md"

    write_jsonl(dossiers_path, dossiers)
    write_jsonl(experiments_path, experiments)
    write_dataset_card(card_path, len(dossiers), len(experiments))

    print(
        f"Exported {len(dossiers)} dossiers -> {dossiers_path.relative_to(ROOT)}"
    )
    print(
        f"Exported {len(experiments)} experiments -> {experiments_path.relative_to(ROOT)}"
    )
    print(f"Wrote Dataset Card -> {card_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
