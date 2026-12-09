#!/usr/bin/env python3
"""Deterministic Markdown generator for Awesome-World-Models-for-LLM-Agents.

Reads:
  - data/papers.json
  - data/surveys.json

Generates:
  - README.md          (Taxonomy-first primary companion portal)
  - docs/by_domain.md  (Complete deduplicated secondary view grouped by interactive world)

Run with `--check` in CI to verify generated Markdown files are strictly in sync
with the JSON database.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
PAPERS_PATH = REPO_ROOT / "data" / "papers.json"
SURVEYS_PATH = REPO_ROOT / "data" / "surveys.json"
TRANSFER_PATH = REPO_ROOT / "data" / "transfer_audit_145.json"
README_PATH = REPO_ROOT / "README.md"
BY_DOMAIN_PATH = REPO_ROOT / "docs" / "by_domain.md"

NON_TEXT_SUBSTRATES = {
    "Pixel / Video Rollouts",
    "3D / Active-View / Physics",
    "Latent & Visual Features",
}

# Verified Table 3 trained-world-model counts (total = 203 / 433 = 46.9%)
SUBSTRATE_TRAINED: dict[str, tuple[int, str]] = {
    "Natural Language & DOM Observations": (43, "73%"),
    "Structured Text & Schemas": (39, "47%"),
    "State Deltas": (26, "74%"),
    "Symbolic Graphs": (11, "19%"),
    "Explicit Belief Carriers": (19, "36%"),
    "Executable Code & PDDL": (16, "25%"),
    "Pixel / Video Rollouts": (16, "59%"),
    "3D / Active-View / Physics": (5, "45%"),
    "Latent & Visual Features": (28, "76%"),
    "Prompt-Only Implicit Probes": (0, "0%"),
}

# Verified Table 8 trained-world-model counts & structural profiles (V=Verif., I=Irrev., S=Stoch.)
DOMAIN_TRAINED_AND_VIS: dict[str, tuple[int, str, str]] = {
    "Web / GUI / OS": (30, "64%", "◐ / ◐ / ◐"),
    "Code / SWE / Tools": (20, "43%", "● / ◐ / –"),
    "Games & Long-Horizon Planning": (33, "41%", "● / – / ◐"),
    "Embodied Robotics & VLN": (44, "51%", "– / ● / ●"),
    "Autonomous Driving": (5, "100%", "– / ● / ●"),
    "Social & User Simulation": (23, "43%", "– / ◐ / ●"),
    "Scientific & Clinical": (7, "32%", "◐ / ◐† / ●"),
    "General Benchmarks & Cross-Domain": (41, "44%", "mixed"),
}

SUBSTRATE_ORDER = [
    (
        "Natural Language & DOM Observations",
        "substrate-natural-language-dom",
        "Open-ended next-state text and accessibility-tree rollouts leveraging pretrained LLM priors directly.",
        "High semantic flexibility; high token latency and verbal hallucination under deep lookahead.",
    ),
    (
        "Structured Text & Schemas",
        "substrate-structured-text-schemas",
        "Typed JSON records, key-value world states, and structured templates anchoring multi-turn memory.",
        "Cleaner parsing and state persistence; still relies on LLM fidelity for constraint tracking.",
    ),
    (
        "State Deltas",
        "substrate-state-deltas",
        "Sparse action-induced state updates predicting only changed predicates or UI elements.",
        "Avoids rewriting static background context; vulnerable to recursive rollout drift.",
    ),
    (
        "Symbolic Graphs",
        "substrate-symbolic-graphs",
        "Entity-relation knowledge graphs, transition graphs, and discrete-time Markov models.",
        "Strong structural composability and formal queries; requires schema/graph maintenance.",
    ),
    (
        "Explicit Belief Carriers",
        "substrate-explicit-belief-carriers",
        "Current latent-state posteriors (H=0), probability tables, and Theory-of-Mind information sets.",
        "Directly addresses partial observability; depends on prior specification and update calibration.",
    ),
    (
        "Executable Code & PDDL",
        "substrate-executable-code-pddl",
        "Synthesized Python simulators, SQL/MCP sandboxes, and PDDL planning domain definitions.",
        "Exact formal verification and deterministic search; brittle on open-ended perceptual worlds.",
    ),
    (
        "Pixel / Video Rollouts",
        "substrate-pixel-video-rollouts",
        "Action-conditioned image/video predictors generating future visual frames or GUI screens.",
        "Strong perceptual grounding for robotics and visual GUIs; heavy latency and open-loop decoupling.",
    ),
    (
        "3D / Active-View / Physics",
        "substrate-3d-active-view-physics",
        "Controllable 3D scene renders, novel-viewpoint synthesis, BEV maps, and physics engines.",
        "Captures 3D occlusion and contact dynamics; constrained by geometry backends and sim-to-real gaps.",
    ),
    (
        "Latent & Visual Features",
        "substrate-latent-visual-features",
        "Continuous latent vectors, visual tokens, or compressed thought slots decoded into actions/values.",
        "Fastest rollout compression and low test-time tokens; opaque for auditing and error attribution.",
    ),
    (
        "Prompt-Only Implicit Probes",
        "substrate-prompt-only-implicit-probes",
        "Diagnostic studies probing implicit world knowledge inside unmodified prompted LLMs.",
        "Isolates latent pretrained dynamics; all entries belong to the dedicated evaluation cohort.",
    ),
]

COUPLING_SPECS = [
    (
        "Decoupled External Engine",
        "`φ ∩ θ = ∅`",
        "High",
        "Medium–High (external call)",
        "High (clean ablation)",
        "External video, 3D/physics, code sandbox, belief tracker, or separate predictor queried via API/tool.",
    ),
    (
        "Shared-Backbone Loop",
        "`φ = θ`",
        "Medium",
        "High (in-context tokens)",
        "Medium (shared priors)",
        "Single LLM/VLM prompted or structured to simulate transitions and select actions in one context loop.",
    ),
    (
        "Deployment-Free Internalized",
        "`φ → θ`",
        "Low",
        "Zero extra WM calls",
        "Low (weight entangled)",
        "World dynamics distilled into policy weights via auxiliary prediction, SFT, or latent refinement.",
    ),
    (
        "Hybrid / Co-Evolution",
        "`φ ↔ θ (iter./hyb.)`",
        "Medium",
        "Adaptive / Gated",
        "Medium (closed-loop drift)",
        "Symbiotic Co-Evolution (Table 4): alternating real–simulated updates or joint-training hybrids (*Agima*).",
    ),
]

CONSUMPTION_SPECS = [
    (
        "Epistemic Grounding & Retrieval",
        "Sec. 5.1",
        "Tracks hidden state beliefs (`H=0`), Theory-of-Mind user intent, or generates forecast keys for memory retrieval.",
    ),
    (
        "Deliberative Foresight & Search",
        "Sec. 5.2",
        "Evaluates candidate actions via lookahead rollouts, tree search (MCTS/MPC), value ranking, or active viewpoint selection.",
    ),
    (
        "Safety Guardrails & Recovery",
        "Sec. 5.3",
        "Pre-commit risk prediction, policy-violation vetoes, probabilistic runtime monitors, and execution-error repair.",
    ),
    (
        "Training, Surrogate RL & Co-Evolution",
        "Sec. 5.4",
        "Synthesizes trajectories, serves as a resettable RL sandbox, provides dense reward signals, or internalizes dynamics into weights.",
    ),
]

DOMAIN_GROUP_ORDER = [
    "Digital & Software-Mediated Worlds",
    "Physical & Embodied Worlds",
    "Social, Interactive-User & Scientific Worlds",
    "General Benchmarks & Cross-Domain",
]

DOMAIN_META = {
    "Web / GUI / OS": (
        "Digital & Software-Mediated Worlds",
        "Text deltas, GUI images, latent slots",
        "UI churn, hidden backend state, branching latency",
    ),
    "Code / SWE / Tools": (
        "Digital & Software-Mediated Worlds",
        "Executable code, schemas, tool traces",
        "Long-tail specs, error-path optimism bias",
    ),
    "Games & Long-Horizon Planning": (
        "Digital & Software-Mediated Worlds",
        "Code/PDDL, graphs, structured text",
        "Sparse credit assignment, play-adequacy gaps",
    ),
    "Embodied Robotics & VLN": (
        "Physical & Embodied Worlds",
        "Video rollouts, 3D views, physics, visual latents",
        "3D occlusion, contact physics, sim-to-real transfer",
    ),
    "Autonomous Driving": (
        "Physical & Embodied Worlds",
        "BEV / layer-wise visual latents",
        "Millisecond control latency, interactive traffic",
    ),
    "Social & User Simulation": (
        "Social, Interactive-User & Scientific Worlds",
        "Belief carriers, personas, semantic latents",
        "Adaptive human intent, sycophancy & compliance bias",
    ),
    "Scientific & Clinical": (
        "Social, Interactive-User & Scientific Worlds",
        "Causal/probabilistic programs, domain simulators",
        "High safety stakes, sparse experimental validation",
    ),
    "General Benchmarks & Cross-Domain": (
        "General Benchmarks & Cross-Domain",
        "Cross-substrate evaluation harnesses & multi-domain frameworks",
        "Compute-matched controls, fidelity–utility decoupling",
    ),
}

TABLE1_SYMBOL = {
    "full": "●",
    "partial": "◐",
    "none": "–",
}


def fmt_table1_cell(raw: str) -> str:
    for note in ("*", "†", "‡", "◇"):
        if raw.endswith(note):
            base = raw[: -len(note)]
            return f"{TABLE1_SYMBOL[base]}<sup>{note}</sup>"
    return TABLE1_SYMBOL[raw]


def md_escape(text: str) -> str:
    return (text or "").replace("|", "/").replace("\n", " ").replace("\r", " ").strip()


def slugify_anchor(text: str) -> str:
    s = text.lower().strip()
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = re.sub(r"\s+", "-", s)
    return s


def fmt_paper_cell(p: dict[str, Any]) -> str:
    title = md_escape(p["title"])
    short = md_escape(p.get("short_name") or "")
    if short and not title.lower().startswith(short.lower()):
        label = f"**{short}**: {title}"
    elif short:
        # Bold the acronym prefix cleanly
        if ":" in title:
            left, right = title.split(":", 1)
            label = f"**{left.strip()}**:{right}"
        else:
            label = f"**{title}**"
    else:
        label = title
    tags = []
    if p.get("cited_in_survey"):
        tags.append("`Cited`")
    if p.get("non_text_verified"):
        tags.append("`Non-Text`")
    suffix = (" " + " ".join(tags)) if tags else ""
    return f"{label}{suffix}"


def fmt_link(p: dict[str, Any]) -> str:
    url = p["url"]
    if p.get("arxiv_id"):
        return f"[arXiv:{p['arxiv_id']}]({url})"
    if p.get("doi"):
        return f"[DOI]({url})"
    return f"[Paper]({url})"


def fmt_coupling_short(coupling: str) -> str:
    return {
        "Decoupled External Engine": "External",
        "Shared-Backbone Loop": "Shared Loop",
        "Deployment-Free Internalized": "Internalized",
        "Hybrid / Co-Evolution": "Co-Evolution",
    }.get(coupling, coupling)


def fmt_substrate_short(sub: str) -> str:
    return {
        "Natural Language & DOM Observations": "NL / DOM",
        "Structured Text & Schemas": "Struct. Text",
        "State Deltas": "State Delta",
        "Symbolic Graphs": "Symbolic Graph",
        "Explicit Belief Carriers": "Belief (H=0)",
        "Executable Code & PDDL": "Code / PDDL",
        "Pixel / Video Rollouts": "Pixel / Video",
        "3D / Active-View / Physics": "3D / Physics",
        "Latent & Visual Features": "Latent",
        "Prompt-Only Implicit Probes": "Implicit Probe",
    }.get(sub, sub)


def sort_papers(papers: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(
        papers,
        key=lambda p: (
            0 if p.get("flagship") else 1,
            -int(p["year"]),
            0 if p.get("cited_in_survey") else 1,
            0 if p.get("pub_track") == "peer_reviewed" else 1,
            p["title"].lower(),
        ),
    )


def render_master_table(papers: list[dict[str, Any]]) -> list[str]:
    lines = [
        "| Year | Paper | Venue | Coupling | Domain | Key Contribution | Link |",
        "| :---: | :--- | :--- | :--- | :--- | :--- | :---: |",
    ]
    for p in papers:
        lines.append(
            f"| {p['year']} | {fmt_paper_cell(p)} | {md_escape(p['venue'])} | "
            f"{fmt_coupling_short(p['axis2_coupling'])} | {md_escape(p['domain'])} | "
            f"{md_escape(p['summary'])} | {fmt_link(p)} |"
        )
    return lines


def render_compact_table(papers: list[dict[str, Any]], include_substrate: bool = True) -> list[str]:
    if include_substrate:
        lines = [
            "| Year | Paper | Venue | Substrate | Domain | Link |",
            "| :---: | :--- | :--- | :--- | :--- | :---: |",
        ]
        for p in papers:
            lines.append(
                f"| {p['year']} | {fmt_paper_cell(p)} | {md_escape(p['venue'])} | "
                f"{fmt_substrate_short(p['axis1_substrate'])} | {md_escape(p['domain'])} | {fmt_link(p)} |"
            )
    else:
        lines = [
            "| Year | Paper | Venue | Coupling | Key Contribution | Link |",
            "| :---: | :--- | :--- | :--- | :--- | :---: |",
        ]
        for p in papers:
            lines.append(
                f"| {p['year']} | {fmt_paper_cell(p)} | {md_escape(p['venue'])} | "
                f"{fmt_coupling_short(p['axis2_coupling'])} | {md_escape(p['summary'])} | {fmt_link(p)} |"
            )
    return lines


def generate_readme(
    data: dict[str, Any],
    surveys_data: dict[str, Any],
    transfer_data: dict[str, Any] | None = None,
) -> str:
    if transfer_data is None and TRANSFER_PATH.exists():
        transfer_data = json.loads(TRANSFER_PATH.read_text(encoding="utf-8"))

    papers: list[dict[str, Any]] = data["papers"]
    meta = data["metadata"]

    total = len(papers)
    n_method = sum(1 for p in papers if p["scope_group"] == "method_system")
    n_eval = sum(1 for p in papers if p["scope_group"] == "evaluation_study")
    n_peer = sum(1 for p in papers if p["pub_track"] == "peer_reviewed")
    n_pre = sum(1 for p in papers if p["pub_track"] == "preprint")
    n_nontext_method = sum(1 for p in papers if p.get("non_text_verified"))
    n_nontext_sub = sum(1 for p in papers if p["axis1_substrate"] in NON_TEXT_SUBSTRATES)
    n_trained = int(meta.get("trained_world_models", 203))
    n_cited = sum(1 for p in papers if p.get("cited_in_survey"))
    year_counts = Counter(p["year"] for p in papers)
    year_summary = ", ".join(f"{y}: {year_counts[y]}" for y in sorted(year_counts))
    n_configs = int(transfer_data["deduplicated_configurations"]) if transfer_data else 145

    by_substrate: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_coupling: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_consumption: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_domain: dict[str, list[dict[str, Any]]] = defaultdict(list)

    for p in papers:
        by_substrate[p["axis1_substrate"]].append(p)
        by_coupling[p["axis2_coupling"]].append(p)
        by_domain[p["domain"]].append(p)
        for c in p["axis3_consumption"]:
            by_consumption[c].append(p)

    n_pix = len(by_substrate["Pixel / Video Rollouts"])
    n_3d = len(by_substrate["3D / Active-View / Physics"])
    n_lat = len(by_substrate["Latent & Visual Features"])
    n_symb = total - n_nontext_sub - len(by_substrate["Prompt-Only Implicit Probes"])
    pre_pct = (100.0 * n_pre / total) if total else 0.0
    trained_pct = (100.0 * n_trained / total) if total else 0.0

    out: list[str] = []

    # --- Header Banner ---
    out.extend(
        [
            "<!-- AUTO-GENERATED FILE: Do not edit README.md manually. Edit data/papers.json and run `python scripts/build_readme.py`. -->",
            "",
            '<div align="center">',
            "",
            "# Awesome World Models for LLM-Based Agents",
            "",
            "**Companion Repository for *\"World Models in LLM-Based Agents: Substrates, Coupling, Consumption, and Evidence\"***",
            "",
            "Yishuo Li<sup>1</sup>, Qi Zhang<sup>1,2,&#42;</sup>, Cong Wang<sup>3</sup><br/>",
            "<sub><sup>1</sup>Tongji University &nbsp;|&nbsp; <sup>2</sup>WorldMind &nbsp;|&nbsp; <sup>3</sup>Qilu University of Technology (Shandong Academy of Sciences)</sub>",
            "",
            "*A structured, continuously updated empirical knowledge base unifying text, code, belief, video, 3D, and latent world models for LLM/VLM agents across substrates, coupling topologies, functional consumption, causal failure audits, and transferability.*",
            "",
            f"[![Survey](https://img.shields.io/badge/Survey-ACM_CSUR_(Under_Review)-1d4f6d?style=flat-square)](#citation) "
            f"[![Core Papers](https://img.shields.io/badge/Core_Corpus-{total}_Audited_Papers-1d6f72?style=flat-square)](#overview) "
            f"[![Non-Text](https://img.shields.io/badge/Non--Text_Substrates-{n_nontext_sub}_Studies-b5533c?style=flat-square)](#substrates) "
            f"[![Trained WMs](https://img.shields.io/badge/Trained_WMs-{n_trained}_({trained_pct:.1f}%25)-2d6a4f?style=flat-square)](#substrates) "
            f"[![Transfer Audit](https://img.shields.io/badge/Transfer_Audit-{n_configs}_Configs-6b4c9a?style=flat-square)](#domains-and-transfer) "
            f"[![Auto-Update](https://img.shields.io/badge/Updates-LLM_Radar_to_Draft_PR-4a5568?style=flat-square)](#auto-update-agent) "
            f"[![License](https://img.shields.io/badge/License-MIT-555555?style=flat-square)](LICENSE)",
            "",
            "[Overview](#overview) | "
            "[News](#news) | "
            "[Taxonomy](#taxonomy) | "
            "[Substrates](#substrates) | "
            "[Coupling](#coupling) | "
            "[Consumption](#consumption) | "
            "[Evaluation & Benchmarks](#evaluation-and-benchmarks) | "
            "[Domains & Transfer](#domains-and-transfer) | "
            "[Related Surveys](#related-surveys) | "
            "[Auto-Update Agent](#auto-update-agent) | "
            "[Contribute](#contribute) | "
            "[Citation](#citation)",
            "",
            "</div>",
            "",
            '<p align="center">',
            '  <img src="assets/overview.png" alt="Conceptual overview and three-axis analytical framework for world models in LLM-based agents" width="96%"/>',
            "</p>",
            '<p align="center"><em>Figure 1: Analytical framework transitioning reactive LLM/VLM loops to world-model-augmented agents along three orthogonal, mutually constraining axes — Substrates (Axis I), Coupling (Axis II), and Consumption (Axis III) — audited via a four-stage causal evidence chain across interactive worlds.</em></p>',
            "",
            "---",
            "",
        ]
    )

    # --- News ---
    out.extend(
        [
            "## News",
            "",
            f"- **[{meta['corpus_cutoff']}] Companion Release ({total} Verified Studies):** Published the complete machine-readable corpus (`data/papers.json`) and 145-configuration transferability audit (`data/transfer_audit_145.json`) matching our screening audit adapted from PRISMA 2020 (`18,263` initial records -> `477` full texts -> `{total}` included: `{n_method}` method systems + `{n_eval}` evaluation/probing studies; `{n_cited}` directly cited core studies across `{meta['total_bib_references']}` survey references).",
            "- **[Automation] LLM Paper Radar Active:** Deployed GitHub Actions (`agent-paper-radar.yml`) and `scripts/llm_paper_triage.py` to screen new arXiv and HuggingFace Daily Papers against our two operational inclusion criteria and open reviewable **Draft Pull Requests**.",
            "- **[Views] Multi-Axis Navigation Ready:** Browse the complete deduplicated catalog by **Substrate** below, cross-indexed by **Coupling**, **Consumption**, and **Evaluation**, or switch to the domain-organized view in [docs/by_domain.md](docs/by_domain.md).",
            "",
        ]
    )

    # --- Overview & Corpus Snapshot ---
    out.extend(
        [
            "## Overview",
            "",
            "Systems labeled *\"world models\"* in LLM agent research embody starkly different architectural commitments — from external video predictors, 3D renderers, and synthesized Python sandboxes to shared-backbone text rollouts and deployment-free weight internalization. This repository maintains the continuously updated empirical database behind our ACM Computing Surveys manuscript, enforcing **two joint operational inclusion criteria** (detailed in [docs/taxonomy.md](docs/taxonomy.md)):",
            "",
            "1. **Substantive LLM/VLM Agent Host (`pi_theta`):** An LLM or VLM handles state interpretation, planning, action selection, or policy learning (excluding classical non-LLM RL controllers and host-less video generators).",
            "2. **Actionable World Modeling (`M_phi`):** A runtime module or predictive training objective maintains an actionable representation of latent state (`H = 0`), action-conditioned transitions (`H >= 1`), adaptive actors, or executable laws (excluding static RAG/episodic memory unless augmented with transition graphs or forecast retrieval).",
            "",
            "### Corpus Snapshot",
            "",
            "| Dimension | Verified Count / Coverage | Details |",
            "| :--- | :--- | :--- |",
            f"| **Audited Core Corpus** | **{total} empirical studies** | {n_method} Method Systems (Axis III) + {n_eval} Dedicated Evaluation & Probing Studies (Sec. 6) |",
            f"| **Publication Profile** | **{n_peer} Peer-Reviewed / {n_pre} Preprints ({pre_pct:.1f}%)** | Initial-release trajectory: {year_summary} (cutoff `{meta['corpus_cutoff']}`) |",
            f"| **Trained World Models** | **{n_trained} / {total} ({trained_pct:.1f}%)** | Studies training a dedicated world model or auxiliary dynamics objective (Tables 3 & 8) |",
            f"| **Non-Text Substrates** | **{n_nontext_sub} primary-substrate studies** | {n_pix} Pixel/Video + {n_3d} 3D/Physics + {n_lat} Latent (plus {n_symb} symbolic/programmatic + {len(by_substrate['Prompt-Only Implicit Probes'])} implicit probes) |",
            f"| **Conservative `Non-Text` Tag** | **{n_nontext_method} verified method studies** | Subset tagged `Non-Text` in row badges below (excludes diagnostic video benchmarks & non-visual text latents) |",
            "| **Axis I: Substrates** | **9 explicit substrates** (+4 implicit probes) | NL/DOM, Structured Schemas, State Deltas, Symbolic Graphs, Explicit Beliefs, Code/PDDL, Pixel/Video, 3D/Physics, Latent |",
            f"| **Axis II: Coupling** | **4 binding topologies** | Decoupled External Engine (`{len(by_coupling['Decoupled External Engine'])}`), Shared-Backbone Loop (`{len(by_coupling['Shared-Backbone Loop'])}`), Deployment-Free Internalized (`{len(by_coupling['Deployment-Free Internalized'])}`), Hybrid / Co-Evolution (`{len(by_coupling['Hybrid / Co-Evolution'])}`) |",
            "| **Axis III: Consumption** | **4 method pathways** (multi-label) | Epistemic Grounding, Deliberative Foresight, Safety & Recovery, Training / Surrogate RL |",
            f"| **Transferability Audit** | **{n_configs} deduplicated configs** | `564` role placements (`491` method + `73` eval) across `28` mechanism families ([`data/transfer_audit_145.json`](data/transfer_audit_145.json)) |",
            "| **Interactive Worlds** | **4 macro-regimes / 8 domains** | Digital (Web/GUI, SWE/Tools, Games/Planning), Embodied (Robotics/VLN, Driving), Social & Scientific, Benchmarks |",
            "",
            f"> **Tag Legend:** `Cited` marks core studies directly cited in the survey manuscript (`{n_cited}` core papers out of `{meta['total_bib_references']}` total references). `Non-Text` marks the `{n_nontext_method}` conservative full-text verified non-text visual, 3D, or visual-latent method studies (a strict subset of the `{n_nontext_sub}` non-text primary-substrate studies in Table 3).",
            "",
            '<p align="center">',
            '  <img src="assets/corpus_stats.png" alt="Screening funnel, initial release trajectory, and paradigm evolution timeline for the 433-paper corpus" width="96%"/>',
            "</p>",
            '<p align="center"><em>Figure 3: Screening funnel (adapted from PRISMA 2020: 18,263 records -> 477 full texts -> 433 core papers), initial-release growth (2023–2026), and paradigm evolution timeline.</em></p>',
            "",
        ]
    )

    # --- Taxonomy ---
    out.extend(
        [
            "## Taxonomy",
            "",
            "Modality-based and text-lifecycle schemes leave orthogonal design distinctions entangled (for example, *WebDreamer* and *MENSA* both prompt natural-language rollouts yet feed opposite consumers; *WebDreamer* and *AAWM/PaW/STP* pursue planning with opposite test-time coupling; *VLMPC* and *WorldVLA* both model visual dynamics yet bind parameters differently). We decompose every system along **three orthogonal mechanism axes**, audited separately via causal evaluation and domain transfer. See [docs/taxonomy.md](docs/taxonomy.md) for formal POMDP definitions, multi-label coding rules, `Eqs. (4)–(5)`, the four-stage attribution chain, and six open research frontiers.",
            "",
            "| Axis | Core Question | Categories | Section / View |",
            "| :--- | :--- | :--- | :--- |",
            "| **Axis I: Substrates** | *What representation `y_t` does `M_phi` expose?* | 9 explicit symbolic, programmatic, visual, 3D, and latent substrates (+4 implicit probes) | [Substrates](#substrates) |",
            "| **Axis II: Coupling** | *How are `M_phi` and `pi_theta` bound at train/test time?* | External Engine (`φ ∩ θ = ∅`), Shared Loop (`φ = θ`), Internalized (`φ → θ`), Symbiotic Co-Evolution (`φ ↔ θ`) | [Coupling](#coupling) |",
            "| **Axis III: Consumption** | *Which agent computation does `y_t` rewrite?* | Epistemic Grounding, Deliberative Foresight, Safety & Recovery, Training & Surrogate RL | [Consumption](#consumption) |",
            "| **Causal Evidence Audit** | *Does predictive fidelity translate into matched utility?* | 4-Stage Attribution Chain (`Fidelity → Utilization → Matched Utility → Transfer`), 5 Failure Regimes, 4-Check Rigor | [Evaluation & Benchmarks](#evaluation-and-benchmarks) |",
            "| **Domain Regimes & Transfer** | *Where do mechanisms transfer or break down?* | Digital, Physical/Embodied, Social/User & Scientific, General Benchmarks + 145-Config Transfer Audit | [Domains & Transfer](#domains-and-transfer) / [by_domain.md](docs/by_domain.md) |",
            "",
            '<p align="center">',
            '  <img src="assets/taxonomy.png" alt="Multi-label three-axis taxonomy and cross-axis routing architecture" width="90%"/>',
            "</p>",
            '<p align="center"><em>Figure 4: Multi-label three-axis mechanism taxonomy (left), cross-axis routing traces of WebDreamer, MENSA, VLMPC, WorldVLA, and PaW/AAWM (right), and separated evaluation and world-regime audits (bottom).</em></p>',
            "",
        ]
    )

    # --- Axis I: Substrates (Complete deduplicated master directory) ---
    out.extend(
        [
            "## Substrates",
            "",
            f"The complete, deduplicated **{total}-paper corpus** organized by **Axis I Representational Substrate** (each paper appears exactly once below: `{n_symb}` symbolic/programmatic + `{n_nontext_sub}` non-text/perceptual = `{n_symb + n_nontext_sub}` explicit, plus `{len(by_substrate['Prompt-Only Implicit Probes'])}` prompt-only implicit probes). Flagship landmark systems are displayed immediately in each subsection; expand the collapsible catalog to browse every verified study in that substrate family.",
            "",
            "| Substrate Family | Papers (`n`) | Trained<sup>&#42;</sup> | Peer-Reviewed | Core Mechanism & Trade-Off | Jump |",
            "| :--- | :---: | :---: | :---: | :--- | :---: |",
        ]
    )
    for sub_name, sub_anchor, desc, tradeoff in SUBSTRATE_ORDER:
        grp = by_substrate[sub_name]
        pr = sum(1 for p in grp if p["pub_track"] == "peer_reviewed")
        tr_cnt, tr_pct = SUBSTRATE_TRAINED[sub_name]
        out.append(
            f"| **{sub_name}** | {len(grp)} | {tr_cnt} ({tr_pct}) | {pr} | {desc} *{tradeoff}* | [Browse](#{sub_anchor}) |"
        )
    out.append("")
    out.append(
        f"<sub><sup>&#42;</sup>Within-row share of papers with a trained world model from paper Table 3 (row denominator `n`; overall `{n_trained} / {total} = {trained_pct:.1f}%`).</sub>"
    )
    out.append("")

    for sub_name, sub_anchor, desc, tradeoff in SUBSTRATE_ORDER:
        grp = sort_papers(by_substrate[sub_name])
        flagships = [p for p in grp if p.get("flagship")]
        # If a substrate has fewer than 3 flagships (e.g. implicit probes), surface top cited/recent up to 4
        if len(flagships) < min(4, len(grp)):
            seen_ids = {p["id"] for p in flagships}
            for p in grp:
                if p["id"] not in seen_ids:
                    flagships.append(p)
                    seen_ids.add(p["id"])
                if len(flagships) >= min(4, len(grp)):
                    break
        flagship_ids = {p["id"] for p in flagships}
        remaining = [p for p in grp if p["id"] not in flagship_ids]

        out.append(f'<a id="{sub_anchor}"></a>')
        out.append("")
        out.append(f"### {sub_name} ({len(grp)} papers)")
        out.append("")
        out.append(f"> {desc} **Trade-off:** {tradeoff}")
        out.append("")
        out.extend(render_master_table(flagships))
        out.append("")
        if remaining:
            out.append("<details>")
            out.append(
                f"<summary><strong>View remaining {len(remaining)} papers in {sub_name}</strong> ({len(grp)} total)</summary>"
            )
            out.append("")
            out.extend(render_master_table(remaining))
            out.append("")
            out.append("</details>")
            out.append("")

    # --- Axis II: Coupling Topologies ---
    out.extend(
        [
            "## Coupling",
            "",
            "Axis II elevates the parameter and execution binding between world model `M_phi` and host policy `pi_theta` to a first-class design axis—contrasting online external simulators against zero-call deployment-free internalization and iterative co-evolution.",
            "",
            "| Coupling Topology | Parameter Binding | Modularity | Test-Time Latency | Causal Attribution | Papers | Architectural Role |",
            "| :--- | :---: | :---: | :---: | :---: | :---: | :--- |",
        ]
    )
    for cname, binding, mod, lat, attr, desc in COUPLING_SPECS:
        grp = by_coupling[cname]
        out.append(
            f"| **{cname}** | {binding} | {mod} | {lat} | {attr} | {len(grp)} | {desc} |"
        )
    out.append("")

    for cname, binding, _, _, _, _ in COUPLING_SPECS:
        grp = sort_papers(by_coupling[cname])
        flagships = [p for p in grp if p.get("flagship")][:8]
        out.append("<details>")
        out.append(
            f"<summary><strong>{cname} ({len(grp)} papers)</strong> — {binding} | Flagships: "
            + ", ".join((p.get("short_name") or p["title"].split(":")[0][:22]) for p in flagships[:5])
            + "</summary>"
        )
        out.append("")
        out.extend(render_compact_table(grp, include_substrate=True))
        out.append("")
        out.append("</details>")
        out.append("")

    # --- Axis III: Functional Consumption Pathways ---
    out.extend(
        [
            "## Consumption",
            "",
            f"Following our **multi-label two-tier coding rule**, the **{n_method} method systems** are mapped to every functional computation rewritten by world-model artifacts `y_t` (systems such as *PRISM*, *WorldEvolver*, and *Agima* activate multiple pathways; the {n_eval} dedicated evaluation studies are cataloged in [Evaluation & Benchmarks](#evaluation-and-benchmarks)).",
            "",
            "| Functional Consumption Pathway | Paper Section | Active Systems | What `y_t` Rewrites in Host `pi_theta` |",
            "| :--- | :---: | :---: | :--- |",
        ]
    )
    for pname, sec, desc in CONSUMPTION_SPECS:
        grp = by_consumption[pname]
        out.append(f"| **{pname}** | {sec} | {len(grp)} | {desc} |")
    out.append("")

    # Flagship cross-pathway showcase immediately visible
    showcase_ids = [
        "arxiv:2609.00455",  # BB-WM
        "doi:10.65109/bbrh3447",  # MENSA
        "doi:10.1109/ro-man72286.2026.11714809",  # PRISM
        "arxiv:2411.06559",  # WebDreamer
        "arxiv:2407.09829",  # VLMPC
        "arxiv:2507.12508",  # MindJourney
        "arxiv:2602.01725",  # SafePred
        "arxiv:2508.00500",  # ProbGuard
        "arxiv:2606.30639",  # WorldEvolver
        "arxiv:2602.10090",  # AWM (Infinity)
        "arxiv:2606.02388",  # PaW
        "arxiv:2606.04627",  # MIRAGE
        "arxiv:2504.21024",  # WebEvolver
    ]
    by_id = {p["id"]: p for p in papers}
    showcase = [by_id[i] for i in showcase_ids if i in by_id]
    out.append("### Flagship Cross-Pathway Comparison")
    out.append("")
    out.append("| Pathway(s) | System | Substrate | Coupling | Key Contribution | Link |")
    out.append("| :--- | :--- | :--- | :--- | :--- | :---: |")
    for p in showcase:
        pws = ", ".join(
            x.replace(" & Retrieval", "")
            .replace(" & Search", "")
            .replace(" & Recovery", "")
            .replace("Training, Surrogate RL & Co-Evolution", "Training / Surrogate RL")
            for x in p["axis3_consumption"]
            if x != "Evaluation, Benchmarks & Probes"
        )
        out.append(
            f"| {pws} | **{p.get('short_name') or p['title'][:28]}** ({p['year']}) | "
            f"{fmt_substrate_short(p['axis1_substrate'])} | {fmt_coupling_short(p['axis2_coupling'])} | "
            f"{md_escape(p['summary'])} | {fmt_link(p)} |"
        )
    out.append("")

    for pname, sec, _ in CONSUMPTION_SPECS:
        grp = sort_papers(by_consumption[pname])
        out.append("<details>")
        out.append(
            f"<summary><strong>Browse all {len(grp)} papers in {pname}</strong> ({sec})</summary>"
        )
        out.append("")
        out.extend(render_compact_table(grp, include_substrate=True))
        out.append("")
        out.append("</details>")
        out.append("")

    # --- Evaluation and Benchmarks ---
    eval_only_papers = sort_papers([p for p in papers if p["scope_group"] == "evaluation_study"])
    all_eval_tagged = sort_papers(by_consumption["Evaluation, Benchmarks & Probes"])
    eval_flagships_ids = [
        "arxiv:2510.18135",  # World-in-World
        "arxiv:2601.03905",  # WM-Tool Audit
        "arxiv:2607.14169",  # Play-Adequacy
        "doi:10.1145/3847352.3848097",  # False Prophets
        "arxiv:2606.03685",  # WM-Recovery
        "arxiv:2608.30067",  # WM-Policy SVD
        "arxiv:2609.00048",  # GUI-CC
        "arxiv:2601.00930",  # AlignUSER
        "arxiv:2602.07055",  # Theory of Space
        "arxiv:2511.14780",  # Ask WhAI
        "arxiv:2610.06637",  # latent-SR
        "arxiv:2609.02885",  # Discriminative WM
    ]
    eval_flagships = [by_id[i] for i in eval_flagships_ids if i in by_id]

    out.extend(
        [
            "## Evaluation and Benchmarks",
            "",
            "Our empirical audit exposes the **Fidelity–Utility Paradox**: higher open-loop predictive accuracy does not automatically improve closed-loop agent control. We evaluate evidence along a **Four-Stage Causal Attribution Chain**:",
            "",
            "`Stage 1: Intrinsic Predictive Fidelity (61.2%)` → `Stage 2: Consumer Utilization (Report–Action Gap)` → `Stage 3: Compute-Matched Downstream Utility (89.6%)` → `Stage 4: Cross-Dynamics Transfer (65.6% OOD splits)`",
            "",
            '<p align="center">',
            '  <img src="assets/attribution_failures.png" alt="Four-stage causal attribution chain, rigor score distribution, and recurring empirical failure modes" width="96%"/>',
            "</p>",
            '<p align="center"><em>Figure 8: (a) Four-stage causal attribution chain and 0–4 methodological rigor check coverage across the corpus. (b) Multi-label frequencies of recurring empirical failure modes across 433 studies (409 empirical negative results + 23 qualitative caveats = 432).</em></p>',
            "",
            "### Methodological Rigor & Five Degradation Regimes (Sec. 6.3–6.4)",
            "",
            "| Rigor Check (`0–4` Score) | Method Systems (`n = 365`) | Full Corpus (`N = 433`) |",
            "| :--- | :---: | :---: |",
            "| Paired intrinsic fidelity + downstream utility (`both_layers`) | 201 (55.1%) | 225 (52.0%) |",
            "| Oracle upper-bound control (`oracle_upper_bound`) | 85 (23.3%) | 107 (24.7%) |",
            "| Compute / cost accounting mention (`cost_accounting`) | 233 (63.8%) | 268 (61.9%) |",
            "| Multi-seed variance or significance test (`stats_rigor`) | 159 (43.6%) | 197 (45.5%) |",
            "| **Passes all 4 checks (`4 / 4`)** | **29 (7.9%)** | **36 (8.3%)** |",
            "",
            "<sub>Peer-reviewed (`n = 103`, mean `1.71/4`) vs. preprints (`n = 330`, mean `1.88/4`): Mann–Whitney `U = 15,707.0, p = 0.232` (within 2026: `1.91` vs. `1.99`, `p = 0.683`; all yearly `p >= 0.48`).</sub>",
            "",
            "| Degradation Regime (Sec. 6.3) | Multi-Label Counts (`N = 433`) | Core Failure Mechanism |",
            "| :--- | :--- | :--- |",
            "| **Compute, Latency, and Context Overhead** | `89` (20.6%) | Branching lookahead & verbose rollouts saturate budgets; top empirical failure |",
            "| **Hallucination, Illegal Transitions, and Coverage Gaps** | Halluc.: `81` (18.7%); Low cov.: `35` (8.1%) | Fabricated UI widgets, error-path optimism bias, omitted rare rules |",
            "| **Rollout Drift, Decay, OOD Shift, and Staleness** | Drift: `85` (19.6%); Decay: `68` (15.7%); OOD: `68` (15.7%); Staleness: `9` (2.1%) | Recursive rollout compounding, belief inertia, non-stationary shift |",
            "| **Counter-Intuitive Degradation and Training Collapse** | Perf. drop: `74` (17.1%); Collapse: `71` (16.4%) | Reward hacking, under-budgeted latent refinement, host forecast misuse |",
            "| **Judge Bias and Oracle Reliance** | Judge bias: `50` (11.5%); Oracle: `48` (11.1%) | Fragile LLM-as-Judge compliance bias, privileged resets, ground-truth state leaks |",
            "",
            "### Flagship Diagnostic Audits & Benchmarks",
            "",
            "| Year | Benchmark / Audit | Venue | Eval Role | Diagnostic Finding | Link |",
            "| :---: | :--- | :--- | :--- | :--- | :---: |",
        ]
    )
    role_labels = {
        "intrinsic_probe": "Intrinsic Probe",
        "closed_loop_utility": "Closed-Loop Utility",
        "wm_as_testbed": "WM-as-Testbed",
        "security_failure_audit": "Security / Failure Audit",
        "none": "Empirical Audit",
    }
    for p in eval_flagships:
        out.append(
            f"| {p['year']} | {fmt_paper_cell(p)} | {md_escape(p['venue'])} | "
            f"{role_labels.get(p['eval_role'], p['eval_role'])} | {md_escape(p['summary'])} | {fmt_link(p)} |"
        )
    out.append("")

    out.append("<details>")
    out.append(
        f"<summary><strong>View all {len(eval_only_papers)} dedicated Evaluation & Probing Studies</strong> (plus {len(all_eval_tagged) - len(eval_only_papers)} method papers with evaluation roles = {len(all_eval_tagged)} total)</summary>"
    )
    out.append("")
    out.extend(render_master_table(eval_only_papers))
    out.append("")
    out.append("</details>")
    out.append("")

    # --- Domains and Transfer ---
    out.extend(
        [
            '<a id="domains"></a>',
            "",
            "## Domains and Transfer",
            "",
            f"World-model efficacy depends critically on domain verifiability (`V`), action irreversibility (`I`), and stochasticity (`S`). Browse the complete **{total}-paper corpus grouped by Interactive World** in **[docs/by_domain.md](docs/by_domain.md)**.",
            "",
            "| World Regime | Domain | Papers (`n`) | Trained<sup>&#42;</sup> | `V / I / S` | Peer-Reviewed | Dominant Substrates | Structural Bottleneck |",
            "| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |",
        ]
    )
    for dom_name, (dgroup, dom_subs, bottleneck) in DOMAIN_META.items():
        grp = by_domain[dom_name]
        pr = sum(1 for p in grp if p["pub_track"] == "peer_reviewed")
        tr_cnt, tr_pct, vis = DOMAIN_TRAINED_AND_VIS[dom_name]
        anchor = slugify_anchor(dom_name)
        out.append(
            f"| {dgroup} | [**{dom_name}**](docs/by_domain.md#{anchor}) | {len(grp)} | {tr_cnt} ({tr_pct}) | {vis} | {pr} | {dom_subs} | {bottleneck} |"
        )
    out.extend(
        [
            "",
            f"<sub><sup>&#42;</sup>Within-row trained-WM share from paper Table 8 (`{n_trained} / {total} = {trained_pct:.1f}%` overall). `V / I / S` = Verifiability / Irreversibility / Stochasticity (`●` high, `◐` moderate, `–` low). <sup>†</sup>Clinical and wet-lab acts are irreversible, whereas offline ML routing is reversible.</sub>",
            "",
            '<p align="center">',
            '  <img src="assets/domains_transfer.png" alt="Cross-domain structural profile and 145-configuration transferability audit" width="96%"/>',
            "</p>",
            '<p align="center"><em>Figure 9: (a) Domain structural profile across verifiability, irreversibility, and stochasticity. (b) Mechanism transferability across 145 deduplicated configurations (564 role placements, 28 recurring mechanism families).</em></p>',
            "",
        ]
    )

    if transfer_data:
        gc = transfer_data["generality_counts"]
        bc = transfer_data["implementation_binding_counts"]
        n_cfg = transfer_data["deduplicated_configurations"]
        n_gen = gc["general"]
        n_cond = gc["conditional"]
        n_lock = bc["domain_bound"]
        n_untest = bc["not_assessed"]
        out.extend(
            [
                "### Transferability Audit (`data/transfer_audit_145.json`)",
                "",
                f"To distinguish **interface transferability** from **genuine dynamics generalization** (Sec. 7.5), [`data/transfer_audit_145.json`](data/transfer_audit_145.json) releases all **`{n_cfg}` deduplicated mechanism configurations** aggregated from **`{transfer_data['total_role_placements']}` role placements** (`{transfer_data['method_system_placements']}` method + `{transfer_data['evaluation_study_placements']}` evaluation) across **`{transfer_data['unique_mechanism_families']}` recurring mechanism families**:",
                "",
                "| Audit Dimension | Category | Count | Share | Interpretation |",
                "| :--- | :--- | :---: | :---: | :--- |",
                f"| **Interface Generality** | General (`G`) | **{n_gen}** | {100.0 * n_gen / n_cfg:.1f}% | Reusable role schema (e.g., ranking, VoC gating, risk vetting) |",
                f"| **Interface Generality** | Conditional (`C`) | **{n_cond}** | {100.0 * n_cond / n_cfg:.1f}% | Depends on domain-specific substrate/physics structure |",
                f"| **Cross-Backend Binding** | Single-Backend Locked | **{n_lock}** | {100.0 * n_lock / n_cfg:.1f}% | Explicitly bound to one simulator or domain engine |",
                f"| **Cross-Backend Binding** | Cross-Backend Untested | **{n_untest}** | {100.0 * n_untest / n_cfg:.1f}% | No certified evaluation under altered transition dynamics/engines |",
                "| **Cross-Backend Binding** | Certified Cross-Engine | **0** | 0.0% | Interface reuse remains conflated with dynamics generalization |",
                "",
            ]
        )

    # --- Related Surveys (Exact v3.18 Paper Table 1 — 10 columns, positive polarity) ---
    out.extend(
        [
            "## Related Surveys",
            "",
            "Exact 10-column coverage matrix from **Table 1** of our survey (generated from [`data/surveys.json`](data/surveys.json)). Legend: `●` Primary / strict | `◐` Partial / mixed | `–` Not covered.",
            "",
            "| Survey (Venue / Year) | LLM Host | Symb. | Vis./3D | Latent | Coupling | Consump. | Evidence Audit | Dig. | Emb. | Soc./Sci. |",
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        ]
    )
    t1_keys = ["llm_host", "symb", "vis_3d", "latent", "coupling", "consump", "evidence", "digital", "embodied", "social_sci"]
    t1_rows = [s for s in surveys_data["surveys"] if s.get("in_table1", True) and "table1" in s]
    ext_rows = [s for s in surveys_data["surveys"] if not s.get("in_table1", True)]

    last_group = None
    for s in t1_rows:
        grp_label = s["group"]
        if grp_label != last_group and grp_label != "This Survey":
            out.append(f"| *{grp_label}* | | | | | | | | | | |")
            last_group = grp_label
        v_str = s.get("table1_venue") or f"{s['venue']} {s['year']}"
        label = (
            f"**{s['citation']}**"
            if s["id"] == "this_survey"
            else f"[{s['citation']}]({s['url']}) ({v_str})"
        )
        cols = [fmt_table1_cell(s["table1"][k]) for k in t1_keys]
        out.append(f"| {label} | " + " | ".join(cols) + " |")
    out.extend(
        [
            "",
            "<sub><sup>&#42;</sup>Li et al. (2026) allow visual/code inputs internally, but restrict exposed transition interfaces to text. <sup>†</sup>Chen et al. (2026) cover 2D GUIs rather than 3D physical scenes. <sup>‡</sup>Huang et al. (2026) take a builder-centric rather than consumer-centric lens. <sup>◇</sup>Coupling rating reflects non-LLM robotic and VLA controllers.</sub>",
            "",
        ]
    )
    if ext_rows:
        ext_links = "; ".join(
            f"[{s['citation']} ({s['title']}, {s['venue']} {s['year']})]({s['url']})" for s in ext_rows
        )
        out.append(
            f"> **Extended inline entry in `data/surveys.json` (cited inline in Sec. 1 & Sec. 3, not a separate row in paper Table 1):** {ext_links}."
        )
        out.append("")

    # --- Auto-Update Agent ---
    out.extend(
        [
            "## Auto-Update Agent",
            "",
            "Pure keyword scrapers fail badly on *\"world model\"* literature because >70% of matches are host-less video generators, classical MuJoCo/Atari MBRL papers, or static RAG frameworks. Instead, this repository ships a **human-in-the-loop LLM Paper Radar** (`scripts/llm_paper_triage.py` + `.github/workflows/agent-paper-radar.yml`):",
            "",
            "1. **Multi-Source Ingestion:** Fetches recent arXiv (`cs.AI`, `cs.CL`, `cs.CV`, `cs.RO`, `cs.LG`) and HuggingFace Daily Papers.",
            "2. **Deterministic Deduplication:** Filters against canonical arXiv IDs, DOIs, and normalized titles in `data/papers.json`.",
            "3. **Criteria-Grounded LLM Triage:** Calls an OpenAI-compatible, Gemini, or Anthropic LLM strictly prompted with our **2 operational inclusion criteria** and **3-axis JSON schema**.",
            "4. **Anti-Hallucination Verification:** Re-verifies every accepted paper's title, authors, year, and URL directly from the arXiv Atom API response—never trusting LLM-paraphrased metadata.",
            "5. **Draft PR Governance:** Appends validated entries, regenerates `README.md` & `docs/by_domain.md`, runs `scripts/validate_data.py`, and opens a **Draft Pull Request** for maintainer sign-off (never direct-pushes to `main`).",
            "",
            "Full design, prompt architecture, and cost analysis: **[docs/auto_update_architecture.md](docs/auto_update_architecture.md)**.",
            "",
        ]
    )

    # --- Contribute ---
    out.extend(
        [
            "## Contribute",
            "",
            "Contributions of new empirical LLM-agent world-model systems, diagnostic audits, and peer-reviewed venue updates are warmly welcome:",
            "",
            "- **Option 1 (No Code — 1 minute):** Submit a paper via our structured [Paper Submission Issue Form](.github/ISSUE_TEMPLATE/submit-paper.yml).",
            "- **Option 2 (Pull Request — 2 minutes):** Add one entry to `data/papers.json` following `data/schema.json`, then run:",
            "  ```bash",
            "  python scripts/build_readme.py",
            "  python scripts/validate_data.py",
            "  ```",
            "- **Option 3 (Local Agent Triage):** Run `python scripts/llm_paper_triage.py --dry-run` (or with an API key) to screen fresh arXiv batches locally.",
            "",
            "See **[CONTRIBUTING.md](CONTRIBUTING.md)** for full instructions and inclusion guidelines.",
            "",
        ]
    )

    # --- Citation ---
    out.extend(
        [
            "## Citation",
            "",
            f"If you find this survey or structured {total}-paper corpus useful in your research, please consider citing:",
            "",
            "```bibtex",
            "@article{li2026worldmodels,",
            "  title   = {World Models in LLM-Based Agents: Substrates, Coupling, Consumption, and Evidence},",
            "  author  = {Li, Yishuo and Zhang, Qi and Wang, Cong},",
            "  journal = {ACM Computing Surveys (Under Review) / arXiv preprint},",
            "  year    = {2026},",
            "  note    = {Companion repository: https://github.com/liyifo/Awesome-World-Models-for-LLM-Agents}",
            "}",
            "```",
            "",
            "---",
            "",
            "<div align=\"center\">",
            "Maintained by Yishuo Li, Qi Zhang, and Cong Wang (Tongji University; WorldMind; Qilu University of Technology (Shandong Academy of Sciences)) | Released under the <a href=\"LICENSE\">MIT License</a>",
            "</div>",
            "",
        ]
    )

    return "\n".join(out)


def generate_by_domain(data: dict[str, Any]) -> str:
    papers: list[dict[str, Any]] = data["papers"]
    meta = data["metadata"]
    by_domain: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for p in papers:
        by_domain[p["domain"]].append(p)

    out: list[str] = [
        "<!-- AUTO-GENERATED FILE: Do not edit docs/by_domain.md manually. Edit data/papers.json and run `python scripts/build_readme.py`. -->",
        "",
        "# Corpus by Interactive World Domain",
        "",
        f"Secondary domain-indexed view of all **{len(papers)} audited empirical papers** (cutoff `{meta['corpus_cutoff']}`), complementing the three-axis mechanism catalog in [README.md](../README.md).",
        "",
        "## Quick Navigation",
        "",
    ]

    for dgroup in DOMAIN_GROUP_ORDER:
        doms = [d for d, (g, _, _) in DOMAIN_META.items() if g == dgroup]
        items = " | ".join(f"[{d}](#{slugify_anchor(d)}) ({len(by_domain[d])})" for d in doms)
        out.append(f"- **{dgroup}:** {items}")
    out.append("")

    for dgroup in DOMAIN_GROUP_ORDER:
        doms = [d for d, (g, _, _) in DOMAIN_META.items() if g == dgroup]
        group_total = sum(len(by_domain[d]) for d in doms)
        out.append(f"## {dgroup} ({group_total} papers)")
        out.append("")
        for d in doms:
            _, dom_subs, bottleneck = DOMAIN_META[d]
            grp = sort_papers(by_domain[d])
            out.append(f"### {d}")
            out.append("")
            tr_cnt, tr_pct, vis = DOMAIN_TRAINED_AND_VIS[d]
            out.append(
                f"> **Count:** {len(grp)} papers | **Trained WMs:** {tr_cnt} ({tr_pct}) | **V / I / S:** {vis} | **Dominant Substrates:** {dom_subs} | **Structural Bottleneck:** {bottleneck}"
            )
            out.append("")
            out.append("| Year | Paper | Venue | Substrate | Coupling | Key Contribution | Link |")
            out.append("| :---: | :--- | :--- | :--- | :--- | :--- | :---: |")
            for p in grp:
                out.append(
                    f"| {p['year']} | {fmt_paper_cell(p)} | {md_escape(p['venue'])} | "
                    f"{fmt_substrate_short(p['axis1_substrate'])} | {fmt_coupling_short(p['axis2_coupling'])} | "
                    f"{md_escape(p['summary'])} | {fmt_link(p)} |"
                )
            out.append("")

    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build README.md and docs/by_domain.md from data/papers.json.")
    parser.add_argument("--papers", type=Path, default=PAPERS_PATH)
    parser.add_argument("--surveys", type=Path, default=SURVEYS_PATH)
    parser.add_argument("--readme", type=Path, default=README_PATH)
    parser.add_argument("--by-domain", type=Path, default=BY_DOMAIN_PATH)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check whether README.md and docs/by_domain.md are in sync without writing.",
    )
    args = parser.parse_args()

    data = json.loads(args.papers.read_text(encoding="utf-8"))
    surveys_data = json.loads(args.surveys.read_text(encoding="utf-8"))

    readme_text = generate_readme(data, surveys_data)
    by_domain_text = generate_by_domain(data)

    if args.check:
        stale = []
        if not args.readme.exists() or args.readme.read_text(encoding="utf-8") != readme_text:
            stale.append(str(args.readme))
        if not args.by_domain.exists() or args.by_domain.read_text(encoding="utf-8") != by_domain_text:
            stale.append(str(args.by_domain))
        if stale:
            print(f"ERROR: Generated files out of sync: {', '.join(stale)}", file=sys.stderr)
            print("Run `python scripts/build_readme.py` to regenerate.", file=sys.stderr)
            return 1
        print("OK: README.md and docs/by_domain.md are strictly in sync with data/papers.json.")
        return 0

    args.readme.write_text(readme_text, encoding="utf-8", newline="\n")
    args.by_domain.parent.mkdir(parents=True, exist_ok=True)
    args.by_domain.write_text(by_domain_text, encoding="utf-8", newline="\n")

    print(
        f"Generated {args.readme.name} ({len(readme_text.encode('utf-8')) / 1024:.1f} KB) "
        f"and {args.by_domain.relative_to(REPO_ROOT)} ({len(by_domain_text.encode('utf-8')) / 1024:.1f} KB) "
        f"from {len(data['papers'])} verified papers."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
