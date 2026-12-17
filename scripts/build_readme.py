#!/usr/bin/env python3
"""Deterministic Markdown generator for Awesome-World-Models-for-LLM-Agents.

Reads:
  - data/papers.json
  - data/surveys.json
  - data/transfer_audit_151.json

Generates:
  - README.md                (Clean primary portal: Latest Papers by date + Papers by Category)
  - docs/by_domain.md        (Full 460-paper catalog grouped by Interactive World Domain)
  - docs/by_coupling.md      (Full 460-paper catalog grouped by Axis II Coupling Topology)
  - docs/by_consumption.md   (Multi-label Axis III Consumption pathways + 72 Evaluation Studies)
  - docs/survey_analysis.md  (Full quantitative audits, figures, rigor checks & 151-config transfer)

Run with `--check` in CI to verify all generated Markdown files are strictly in sync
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
TRANSFER_PATH = REPO_ROOT / "data" / "transfer_audit_151.json"

README_PATH = REPO_ROOT / "README.md"
BY_DOMAIN_PATH = REPO_ROOT / "docs" / "by_domain.md"
BY_COUPLING_PATH = REPO_ROOT / "docs" / "by_coupling.md"
BY_CONSUMPTION_PATH = REPO_ROOT / "docs" / "by_consumption.md"
SURVEY_ANALYSIS_PATH = REPO_ROOT / "docs" / "survey_analysis.md"

REPO_SLUG = "Tongji-CAC-Lab/Awesome-World-Models-for-LLM-Agents"
PAGES_URL = "https://tongji-cac-lab.github.io/Awesome-World-Models-for-LLM-Agents/"
PREPRINT_URL = "https://www.preprints.org/manuscript/202612.1878"

NON_TEXT_SUBSTRATES = {
    "Pixel / Video Rollouts",
    "3D / Active-View / Physics",
    "Latent & Visual Features",
}

SUBSTRATE_ORDER = [
    (
        "1.1",
        "Natural Language & DOM Observations",
        "substrate-natural-language-dom",
        "Open-ended next-state text and accessibility-tree rollouts leveraging pretrained LLM priors directly.",
        "High semantic flexibility; high token latency and verbal hallucination under deep lookahead.",
    ),
    (
        "1.2",
        "Structured Text & Schemas",
        "substrate-structured-text-schemas",
        "Typed JSON records, key-value world states, and structured templates anchoring multi-turn memory.",
        "Cleaner parsing and state persistence; omits hidden backend state unless explicitly grounded.",
    ),
    (
        "1.3",
        "State Deltas",
        "substrate-state-deltas",
        "Sparse action-induced state updates predicting only changed predicates or UI elements.",
        "Avoids rewriting static background context; vulnerable to recursive rollout drift.",
    ),
    (
        "1.4",
        "Symbolic Graphs",
        "substrate-symbolic-graphs",
        "Entity-relation knowledge graphs, transition graphs, and discrete-time Markov models.",
        "Strong structural composability and formal queries; requires extraction and graph maintenance.",
    ),
    (
        "1.5",
        "Explicit Belief Carriers",
        "substrate-explicit-belief-carriers",
        "Current latent-state posteriors (H = 0), probability tables, and Theory-of-Mind information sets.",
        "Directly addresses partial observability; depends on prior specification and calibration.",
    ),
    (
        "1.6",
        "Executable Code & PDDL",
        "substrate-executable-code-pddl",
        "Synthesized Python simulators, SQL/MCP sandboxes, and PDDL planning domain definitions.",
        "Exact formal verification and deterministic replay; can omit rare edge-case rules.",
    ),
    (
        "1.7",
        "Pixel / Video Rollouts",
        "substrate-pixel-video-rollouts",
        "Action-conditioned image/video predictors generating future visual frames or GUI screens.",
        "Strong perceptual grounding for robotics and visual GUIs; steep latency and open-loop decoupling.",
    ),
    (
        "1.8",
        "3D / Active-View / Physics",
        "substrate-3d-active-view-physics",
        "Controllable 3D scene renders, novel-viewpoint synthesis, BEV maps, and physics engines.",
        "Captures 3D occlusion and contact dynamics; rigid geometry backend coupling.",
    ),
    (
        "1.9",
        "Latent & Visual Features",
        "substrate-latent-visual-features",
        "Continuous latent vectors, visual tokens, or compressed thought slots decoded into actions/values.",
        "Compact rollout compression and low test-time latency; opaque for error attribution.",
    ),
    (
        "1.10",
        "Prompt-Only Implicit Probes",
        "substrate-prompt-only-implicit-probes",
        "Diagnostic studies probing innate transition priors inside unmodified prompted LLMs.",
        "Evaluation-only cohort isolating implicit knowledge without explicit wrappers.",
    ),
]

# Verified trained-world-model counts (total = 218 / 460 = 47.4%)
SUBSTRATE_TRAINED: dict[str, tuple[int, str]] = {
    "Natural Language & DOM Observations": (43, "73%"),
    "Structured Text & Schemas": (42, "48%"),
    "State Deltas": (28, "76%"),
    "Symbolic Graphs": (12, "19%"),
    "Explicit Belief Carriers": (20, "36%"),
    "Executable Code & PDDL": (17, "25%"),
    "Pixel / Video Rollouts": (19, "58%"),
    "3D / Active-View / Physics": (7, "50%"),
    "Latent & Visual Features": (30, "77%"),
    "Prompt-Only Implicit Probes": (0, "0%"),
}

COUPLING_SPECS = [
    (
        "Decoupled External Engine",
        "decoupled-external-engine",
        "`φ ∩ θ = ∅`",
        "High",
        "External call / sim. latency",
        "High (clean ablation)",
        "External video, 3D/physics, code sandbox, belief tracker, or separate predictor queried via API/tool.",
    ),
    (
        "Shared-Backbone Loop",
        "shared-backbone-loop",
        "`φ = θ`",
        "Medium",
        "High (in-context tokens)",
        "Medium (shared priors)",
        "Single LLM/VLM prompted or structured to simulate transitions and select actions in one context loop.",
    ),
    (
        "Deployment-Free Internalized",
        "deployment-free-internalized",
        "`φ → θ`",
        "Low",
        "Zero extra WM calls",
        "Low (weight entangled)",
        "World dynamics distilled into policy weights during training for zero runtime simulator calls.",
    ),
    (
        "Hybrid / Co-Evolution",
        "hybrid-co-evolution",
        "`φ ↔ θ (iter./hyb.)`",
        "Medium",
        "Adaptive / gated",
        "Medium (coupled drift)",
        "Symbiotic Co-Evolution: alternating real–simulated updates or joint-training hybrids (*Agima*).",
    ),
]

CONSUMPTION_SPECS = [
    (
        "Epistemic Grounding & Retrieval",
        "epistemic-grounding-and-retrieval",
        "Tracks hidden state beliefs (`H = 0`), Theory-of-Mind user intent, or forecast keys for memory retrieval.",
    ),
    (
        "Deliberative Foresight & Search",
        "deliberative-foresight-and-search",
        "Evaluates candidate actions via lookahead rollouts, tree search (MCTS/MPC), value ranking, or VoC gating.",
    ),
    (
        "Safety Guardrails & Recovery",
        "safety-guardrails-and-recovery",
        "Pre-commit risk vetting, hard policy vetoes, probabilistic runtime monitors, and post-execution error recovery.",
    ),
    (
        "Training, Surrogate RL & Co-Evolution",
        "training-surrogate-rl-and-co-evolution",
        "Synthesizes trajectories, serves as a resettable RL sandbox, provides rewards, or internalizes dynamics into weights.",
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
        "Sparse credit assignment, rare-rule adequacy",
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

DOMAIN_TRAINED_AND_VIS: dict[str, tuple[int, str, str]] = {
    "Web / GUI / OS": (30, "60%", "◐ / ◐ / ◐"),
    "Code / SWE / Tools": (22, "44%", "● / ◐ / –"),
    "Games & Long-Horizon Planning": (34, "40%", "● / – / ◐"),
    "Embodied Robotics & VLN": (53, "55%", "– / ● / ●"),
    "Autonomous Driving": (5, "83%", "– / ● / ●"),
    "Social & User Simulation": (24, "44%", "– / ◐ / ●"),
    "Scientific & Clinical": (7, "32%", "◐ / ◐† / ●"),
    "General Benchmarks & Cross-Domain": (43, "45%", "mixed"),
}

TABLE1_SYMBOL = {
    "full": "●",
    "partial": "◐",
    "none": "–",
}

ROLE_LABELS = {
    "intrinsic_probe": "Intrinsic Probe",
    "closed_loop_utility": "Closed-Loop Utility",
    "wm_as_testbed": "WM-as-Testbed",
    "security_failure_audit": "Safety / Failure Audit",
    "none": "Empirical Audit",
}


def md_escape(text: str) -> str:
    return (text or "").replace("|", "/").replace("\n", " ").replace("\r", " ").strip()


def slugify_anchor(text: str) -> str:
    s = text.lower().strip()
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = re.sub(r"\s+", "-", s)
    return s


def fmt_table1_cell(raw: str) -> str:
    for note in ("*", "†", "‡", "◇"):
        if raw.endswith(note):
            base = raw[: -len(note)]
            return f"{TABLE1_SYMBOL[base]}<sup>{note}</sup>"
    return TABLE1_SYMBOL[raw]


def extract_date_key(p: dict[str, Any]) -> tuple[int, int, int]:
    """Return sortable (year, month, seq_num) staying strictly inside p['year']."""
    year = int(p["year"])
    arx = (p.get("arxiv_id") or "").strip()
    m = re.match(r"^(\d{2})(\d{2})\.(\d+)", arx)
    if m:
        ay = 2000 + int(m.group(1))
        am = int(m.group(2))
        num = int(m.group(3))
        if ay == year and 1 <= am <= 12:
            return (year, am, num)
    doi = (p.get("doi") or "").strip()
    dm = re.search(r"(\d{4})\.(\d{2})\.(\d{2})", doi)
    if dm and int(dm.group(1)) == year and 1 <= int(dm.group(2)) <= 12:
        return (year, int(dm.group(2)), int(dm.group(3)))
    pm = re.search(r"preprints(\d{4})(\d{2})\.(\d+)", doi, re.I)
    if pm and int(pm.group(1)) == year and 1 <= int(pm.group(2)) <= 12:
        return (year, int(pm.group(2)), int(pm.group(3)))
    pub = (p.get("published_date") or "").strip()
    pub_m = re.match(r"^(\d{4})-(\d{2})(?:-(\d{2}))?$", pub)
    if pub_m and int(pub_m.group(1)) == year and 1 <= int(pub_m.group(2)) <= 12:
        return (year, int(pub_m.group(2)), int(pub_m.group(3) or 0))
    if is_pending(p):
        ad = (p.get("added_date") or "").strip()
        ad_m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", ad)
        if ad_m and int(ad_m.group(1)) == year and 1 <= int(ad_m.group(2)) <= 12:
            return (year, int(ad_m.group(2)), int(ad_m.group(3)))
    return (year, 0, 0)


def fmt_date(p: dict[str, Any]) -> str:
    y, m, _ = extract_date_key(p)
    return f"{y}.{m:02d}" if m > 0 else f"{y}"


def fmt_venue_short(venue: str) -> str:
    v = md_escape(venue)
    v = re.sub(r"^arXiv\s+\d{4}$", "arXiv", v)
    v = re.sub(r"^Proc\.\s+", "", v)
    v = re.sub(r"^Findings of\s+", "Findings ", v)
    return v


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


def fmt_domain_short(domain: str) -> str:
    return {
        "Web / GUI / OS": "Web / GUI",
        "Code / SWE / Tools": "Code / Tools",
        "Games & Long-Horizon Planning": "Games / Plan.",
        "Embodied Robotics & VLN": "Embodied / VLN",
        "Autonomous Driving": "Driving",
        "Social & User Simulation": "Social / User",
        "Scientific & Clinical": "Sci. / Clinical",
        "General Benchmarks & Cross-Domain": "Benchmarks",
    }.get(domain, domain)


def is_pending(p: dict[str, Any]) -> bool:
    return p.get("review_status") == "auto_pending"


def fmt_cnt(grp: list[dict[str, Any]]) -> str:
    """Display audited count with optional '(+k)' suffix for auto-pending entries."""
    n_p = sum(1 for p in grp if is_pending(p))
    n_v = len(grp) - n_p
    return f"{n_v} (+{n_p})" if n_p > 0 else f"{n_v}"


def tex_escape(text: str) -> str:
    s = md_escape(text)
    repl = [
        ("\\", r"\textbackslash "),
        ("{", r"\{"),
        ("}", r"\}"),
        ("$", r"\$"),
        ("%", r"\%"),
        ("&", r"\&"),
        ("#", r"\#"),
        ("_", r"\_"),
        ("^", r"\^{}"),
        ("~", r"\~{}"),
    ]
    for a, b in repl:
        s = s.replace(a, b)
    return s


def fmt_muted_md(text: str, words_per_chunk: int = 4) -> str:
    """Render muted gray text in GitHub Markdown (light/dark safe) with clean word wrapping."""
    words = md_escape(text).split()
    if not words:
        return ""
    chunks = [
        " ".join(words[i : i + words_per_chunk])
        for i in range(0, len(words), words_per_chunk)
    ]
    return " ".join(rf"$\color{{#656d76}}{{\textsf{{{tex_escape(c)}}}}}$" for c in chunks)


def fmt_title_plain(p: dict[str, Any]) -> str:
    title = md_escape(p["title"])
    short = md_escape(p.get("short_name") or "")
    if short and not title.lower().startswith(short.lower()):
        return f"{short}: {title}"
    return title


def fmt_title_bold(p: dict[str, Any]) -> str:
    if is_pending(p):
        return r"$\color{#656d76}{\textsf{[Auto-Pending]}}$ " + fmt_muted_md(fmt_title_plain(p))
    title = md_escape(p["title"])
    short = md_escape(p.get("short_name") or "")
    if short and not title.lower().startswith(short.lower()):
        return f"**{short}**: {title}"
    if short and ":" in title:
        left, right = title.split(":", 1)
        return f"**{left.strip()}**:{right}"
    if short:
        return f"**{title}**"
    return title


def fmt_link_short(p: dict[str, Any]) -> str:
    url = p["url"]
    if p.get("arxiv_id"):
        return f"[arXiv]({url})"
    if p.get("doi"):
        return f"[DOI]({url})"
    return f"[Paper]({url})"


def sort_chrono(papers: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Pin auto-pending entries at the top for immediate visibility, then newest YYYY.MM first."""
    return sorted(
        papers,
        key=lambda p: (
            0 if is_pending(p) else 1,
            -extract_date_key(p)[0],
            -extract_date_key(p)[1],
            -extract_date_key(p)[2],
            p["title"].lower(),
        ),
    )


def sort_category(papers: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Pin auto-pending entries at the top, then reverse-chronological (newest YYYY.MM first)."""
    return sort_chrono(papers)


def render_chrono_lines(papers: list[dict[str, Any]], start_idx: int = 1) -> list[str]:
    lines = []
    for idx, p in enumerate(papers, start_idx):
        d_str = fmt_date(p)
        v_str = fmt_venue_short(p["venue"])
        prefix = f"[{d_str}, {v_str}]" if v_str != "arXiv" else f"[arXiv {d_str}]"
        lines.append(
            f"{idx}. `{prefix}` {fmt_title_bold(p)} [[paper]]({p['url']})"
        )
    return lines


def render_category_table(papers: list[dict[str, Any]]) -> list[str]:
    lines = [
        "| Paper | Venue | Date | Coupling / Domain | Link |",
        "| :--- | :--- | :---: | :--- | :---: |",
    ]
    for p in papers:
        if is_pending(p):
            tag = fmt_muted_md(f"{fmt_coupling_short(p['axis2_coupling'])} / {fmt_domain_short(p['domain'])}")
            lines.append(
                f"| {fmt_title_bold(p)} | {fmt_muted_md(fmt_venue_short(p['venue']))} | "
                f"{fmt_muted_md(fmt_date(p))} | {tag} | {fmt_link_short(p)} |"
            )
        else:
            tag = f"<kbd>{fmt_coupling_short(p['axis2_coupling'])}</kbd> {fmt_domain_short(p['domain'])}"
            lines.append(
                f"| {fmt_title_bold(p)} | {fmt_venue_short(p['venue'])} | {fmt_date(p)} | {tag} | {fmt_link_short(p)} |"
            )
    return lines


def render_detailed_table(
    papers: list[dict[str, Any]], mode: str = "domain"
) -> list[str]:
    if mode == "domain":
        lines = [
            "| Date | Paper | Venue | Substrate | Coupling | Key Contribution | Link |",
            "| :---: | :--- | :--- | :--- | :--- | :--- | :---: |",
        ]
        for p in papers:
            if is_pending(p):
                lines.append(
                    f"| {fmt_muted_md(fmt_date(p))} | {fmt_title_bold(p)} | {fmt_muted_md(fmt_venue_short(p['venue']))} | "
                    f"{fmt_muted_md(fmt_substrate_short(p['axis1_substrate']))} | {fmt_muted_md(fmt_coupling_short(p['axis2_coupling']))} | "
                    f"{fmt_muted_md(p['summary'])} | {fmt_link_short(p)} |"
                )
            else:
                lines.append(
                    f"| {fmt_date(p)} | {fmt_title_bold(p)} | {fmt_venue_short(p['venue'])} | "
                    f"{fmt_substrate_short(p['axis1_substrate'])} | {fmt_coupling_short(p['axis2_coupling'])} | "
                    f"{md_escape(p['summary'])} | {fmt_link_short(p)} |"
                )
    elif mode == "coupling":
        lines = [
            "| Date | Paper | Venue | Substrate | Domain | Key Contribution | Link |",
            "| :---: | :--- | :--- | :--- | :--- | :--- | :---: |",
        ]
        for p in papers:
            if is_pending(p):
                lines.append(
                    f"| {fmt_muted_md(fmt_date(p))} | {fmt_title_bold(p)} | {fmt_muted_md(fmt_venue_short(p['venue']))} | "
                    f"{fmt_muted_md(fmt_substrate_short(p['axis1_substrate']))} | {fmt_muted_md(fmt_domain_short(p['domain']))} | "
                    f"{fmt_muted_md(p['summary'])} | {fmt_link_short(p)} |"
                )
            else:
                lines.append(
                    f"| {fmt_date(p)} | {fmt_title_bold(p)} | {fmt_venue_short(p['venue'])} | "
                    f"{fmt_substrate_short(p['axis1_substrate'])} | {fmt_domain_short(p['domain'])} | "
                    f"{md_escape(p['summary'])} | {fmt_link_short(p)} |"
                )
    else:  # consumption / eval
        lines = [
            "| Date | Paper | Venue | Substrate | Coupling | Domain | Link |",
            "| :---: | :--- | :--- | :--- | :--- | :--- | :---: |",
        ]
        for p in papers:
            if is_pending(p):
                lines.append(
                    f"| {fmt_muted_md(fmt_date(p))} | {fmt_title_bold(p)} | {fmt_muted_md(fmt_venue_short(p['venue']))} | "
                    f"{fmt_muted_md(fmt_substrate_short(p['axis1_substrate']))} | {fmt_muted_md(fmt_coupling_short(p['axis2_coupling']))} | "
                    f"{fmt_muted_md(fmt_domain_short(p['domain']))} | {fmt_link_short(p)} |"
                )
            else:
                lines.append(
                    f"| {fmt_date(p)} | {fmt_title_bold(p)} | {fmt_venue_short(p['venue'])} | "
                    f"{fmt_substrate_short(p['axis1_substrate'])} | {fmt_coupling_short(p['axis2_coupling'])} | "
                    f"{fmt_domain_short(p['domain'])} | {fmt_link_short(p)} |"
                )
    return lines


def render_table1_matrix(surveys_data: dict[str, Any]) -> list[str]:
    out = [
        "Legend: `●` Primary / strict | `◐` Partial / mixed | `–` Not covered.",
        "",
        "| Survey (Venue / Year) | LLM Host | Symb. | Vis./3D | Latent | Coupling | Consump. | Evidence Audit | Dig. | Emb. | Soc./Sci. |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    t1_keys = [
        "llm_host",
        "symb",
        "vis_3d",
        "latent",
        "coupling",
        "consump",
        "evidence",
        "digital",
        "embodied",
        "social_sci",
    ]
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
            f"[**{s['citation']}**]({s['url']}) ({v_str})"
            if s["id"] == "this_survey"
            else f"[{s['citation']}]({s['url']}) ({v_str})"
        )
        cols = [fmt_table1_cell(s["table1"][k]) for k in t1_keys]
        out.append(f"| {label} | " + " | ".join(cols) + " |")
    out.extend(
        [
            "",
            "<sub><sup>&#42;</sup>Li et al. (2026) restrict exposed transition interfaces to text. <sup>†</sup>Chen et al. (2026) cover 2D GUIs rather than 3D physical scenes. <sup>‡</sup>Huang et al. (2026) adopt a builder-centric rather than consumer-centric lens. <sup>◇</sup>Coupling rating reflects non-LLM robotic/VLA controllers.</sub>",
            "",
        ]
    )
    if ext_rows:
        ext_links = "; ".join(
            f"[{s['citation']} (*{s['title']}*, {s['venue']} {s['year']})]({s['url']})" for s in ext_rows
        )
        out.append(
            f"> *Extended inline entry in `data/surveys.json`:* {ext_links}."
        )
        out.append("")
    return out


def generate_readme(
    data: dict[str, Any],
    surveys_data: dict[str, Any],
    transfer_data: dict[str, Any] | None = None,
) -> str:
    if transfer_data is None and TRANSFER_PATH.exists():
        transfer_data = json.loads(TRANSFER_PATH.read_text(encoding="utf-8"))

    papers: list[dict[str, Any]] = data["papers"]
    meta = data["metadata"]

    pending_papers: list[dict[str, Any]] = sort_chrono([p for p in papers if is_pending(p)])
    verified_papers: list[dict[str, Any]] = [p for p in papers if not is_pending(p)]
    n_pending = len(pending_papers)
    n_verified = len(verified_papers)
    # All audited corpus metrics strictly use full-text verified papers (auto_pending never distorts headline stats)
    n_v_method = sum(1 for p in verified_papers if p["scope_group"] == "method_system")
    n_v_eval = sum(1 for p in verified_papers if p["scope_group"] == "evaluation_study")
    n_v_peer = sum(1 for p in verified_papers if p["pub_track"] == "peer_reviewed")
    n_v_pre = sum(1 for p in verified_papers if p["pub_track"] == "preprint")
    n_v_nontext_sub = sum(1 for p in verified_papers if p["axis1_substrate"] in NON_TEXT_SUBSTRATES)
    n_trained = int(meta.get("trained_world_models", 218))
    audit_denom = n_verified if n_verified > 0 else len(papers)
    trained_pct = (100.0 * n_trained / audit_denom) if audit_denom else 0.0
    n_configs = int(transfer_data["deduplicated_configurations"]) if transfer_data else 151

    verified_by_year: dict[int, list[dict[str, Any]]] = defaultdict(list)
    by_substrate: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_coupling: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_consumption: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_domain: dict[str, list[dict[str, Any]]] = defaultdict(list)
    v_by_substrate: dict[str, list[dict[str, Any]]] = defaultdict(list)
    v_by_coupling: dict[str, list[dict[str, Any]]] = defaultdict(list)

    for p in papers:
        by_substrate[p["axis1_substrate"]].append(p)
        by_coupling[p["axis2_coupling"]].append(p)
        by_domain[p["domain"]].append(p)
        for c in p["axis3_consumption"]:
            by_consumption[c].append(p)
        if not is_pending(p):
            verified_by_year[int(p["year"])].append(p)
            v_by_substrate[p["axis1_substrate"]].append(p)
            v_by_coupling[p["axis2_coupling"]].append(p)

    n_pix = len(v_by_substrate["Pixel / Video Rollouts"])
    n_3d = len(v_by_substrate["3D / Active-View / Physics"])
    n_lat = len(v_by_substrate["Latent & Visual Features"])
    n_probes = len(v_by_substrate["Prompt-Only Implicit Probes"])
    n_symb = n_verified - n_v_nontext_sub - n_probes
    years_desc = sorted(verified_by_year.keys(), reverse=True)

    eval_all = [p for p in papers if p["scope_group"] == "evaluation_study"]
    pending_badge = (
        f"[![Auto-Pending](https://img.shields.io/badge/Auto--Pending-+{n_pending}-656d76?style=flat-square)](#auto-pending) "
        if n_pending > 0
        else ""
    )

    out: list[str] = [
        "<!-- AUTO-GENERATED FILE: Do not edit README.md manually. Edit data/papers.json and run `python scripts/build_readme.py`. -->",
        "",
        '<div align="center">',
        f'<a href="{PAGES_URL}">',
        "  <picture>",
        '    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">',
        '    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">',
        '    <img alt="Awesome World Models for LLM-Based Agents" src="assets/banner-light.svg" width="100%">',
        "  </picture>",
        "</a>",
        "",
        "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) "
        f"[![Preprint](https://img.shields.io/badge/Preprint-Preprints.org-b84a27?style=flat-square)]({PREPRINT_URL}) "
        f"[![Audited Papers](https://img.shields.io/badge/Papers-{n_verified}-1d6f72?style=flat-square)](#latest-papers) "
        + pending_badge
        + f"[![Web Explorer](https://img.shields.io/badge/Web_Explorer-Interactive-1d4f6d?style=flat-square&logo=githubpages&logoColor=white)]({PAGES_URL}) "
        f"[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-2d6a4f?style=flat-square)](CONTRIBUTING.md) "
        "[![License: MIT](https://img.shields.io/badge/License-MIT-555555?style=flat-square)](LICENSE) "
        f"[![GitHub Stars](https://img.shields.io/github/stars/{REPO_SLUG}?style=social)](https://github.com/{REPO_SLUG}/stargazers)",
        "",
        f"**{n_verified} full-text audited papers** (`{n_v_method}` method systems + `{n_v_eval}` evaluation studies | **{n_v_peer}** peer-reviewed, **{n_v_pre}** preprints)"
        + (f" + **{n_pending} auto-pending**" if n_pending > 0 else "")
        + f" | **Last updated:** `{meta['corpus_cutoff']}`",
        "",
        "</div>",
        "",
        "A continuously updated reading list of empirical research on **world models for LLM- and VLM-based agents** — spanning text, schemas, state deltas, graphs, beliefs, executable code/PDDL, video rollouts, 3D/physics engines, and latent features. Every included paper pairs a **substantive LLM/VLM agent host** with an **actionable world-modeling mechanism** (excluding host-less video generators, non-LLM RL controllers, and static RAG memory).",
        "",
        f"> 🌐 **Prefer interactive search & filtering?** Open the **[Web Paper Explorer]({PAGES_URL})** to search full summaries, filter across all three taxonomy axes + domain + year + venue, and copy BibTeX in one click.",
        "",
        "1. **Conceptual Framework:** We organize systems along three orthogonal choices — **Substrates** (what representation is predicted), **Coupling** (how the world model binds to the policy), and **Consumption** (how the agent uses predictions) — audited separately for causal utility across domains.",
        "",
        '<p align="center">',
        '  <img src="assets/overview.png" alt="Three-axis conceptual overview of world models in LLM-based agents" width="96%"/>',
        "</p>",
        "",
        f"2. **Corpus Trends & Key Takeaways** *(`N = {audit_denom}` full-text audited corpus; auto-pending items are excluded from audited statistics until full-text verified — full figures, failure audit, and {n_configs}-config transferability tables in [docs/survey_analysis.md](docs/survey_analysis.md))*:",
        "",
        f"- **Substrates (`N = {audit_denom}`):** `{n_symb}` symbolic/programmatic, `{n_v_nontext_sub}` non-text (`{n_pix}` pixel/video, `{n_3d}` 3D/physics, `{n_lat}` latent), and `{n_probes}` prompt-only implicit probes.",
        f"- **Training & Coupling (`N = {audit_denom}`):** `{n_trained} / {audit_denom}` (`{trained_pct:.1f}%`) train a world model; `{len(v_by_coupling['Decoupled External Engine'])}` use external engines, `{len(v_by_coupling['Shared-Backbone Loop'])}` share the backbone, `{len(v_by_coupling['Deployment-Free Internalized'])}` internalize dynamics for zero test-time calls, and `{len(v_by_coupling['Hybrid / Co-Evolution'])}` co-evolve.",
        f"- **Evaluation Reality (`N = {audit_denom}`):** `436` papers (`94.8%`) report empirical negative results (top failure: compute/latency overhead at `22.2%`), and only `43 / {audit_denom}` (`9.3%`) satisfy all four methodological rigor checks.",
        "",
        '<p align="center">',
        '  <img src="assets/corpus_stats.png" alt="Screening funnel, publication growth, and paradigm timeline" width="96%"/>',
        "</p>",
        '<p align="center"><em>Figure reflects the frozen manuscript snapshot (<code>N = 441</code> through <code>2026-12-09</code>); all tables and JSON data reflect the living full-text corpus (<code>N = 460</code> through <code>2026-12-16</code>).</em></p>',
        "",
        "## News",
        "",
        "- **`[2026-12-16]`** Living full-text corpus update (**`N = 460` full-text verified papers**: `388` method systems + `72` evaluation studies; `183` peer-reviewed + `277` preprints): screened 39 new arXiv/OpenAlex/Crossref/WisPaper candidates from full PDFs, admitting **19 verified papers** (`17` methods + `2` evaluation benchmarks, including *CoWISE*, *HarnessWorld*, *Closure*, *CoMind*, *PLAR*, *WorldEdit*, *EquationsNotNetworks*, *Bri4Dge*, *Steer-S1*, *VTA*, *Advantage-Change Querying*, and NeurIPS 2026 *Social-JEPA / LID-Bench*) and updating the transfer audit to **`151` deduplicated configurations** (`data/transfer_audit_151.json`, `618` placements). Survey manuscript snapshot remains frozen at `N = 441` (`2026-12-09`).",
        "- **`[2026-12-09]`** Full-text corpus update synced with the revised manuscript (**`N = 441` full-text verified papers**: `371` method systems + `70` evaluation studies; `181` peer-reviewed + `260` preprints; 8 new full-text additions after excluding abstract-triage candidates *HAWM* and *GridWorld-VLM* under C1), updated **`147`-configuration transfer audit** (`580` placements), refreshed all figures, and upgraded Li et al. (*Bridging the Agent-World Gap*) to **IEEE TSMC 2026**.",
        "- **`[2026-12-05]`** Released the structured **433-paper survey corpus** ([`data/papers.json`](data/papers.json)) and **145-configuration transfer audit** (upgraded to `147` on `2026-12-09`), organized both **chronologically** and **by taxonomy**.",
        "- **`[Automation]`** Enabled a daily (`08:47 BJT / 00:47 UTC`) GitHub Actions **LLM Paper Radar** ([`docs/auto_update_architecture.md`](docs/auto_update_architecture.md)) that triages new arXiv, HuggingFace Daily, OpenAlex, and Crossref papers (all keyless/free) and auto-syncs validated additions to `main` (paper list only; auto-added entries are pinned at the top of each list in muted gray as `[Auto-Pending]` until full-text verified).",
        f"- **`[Preprint]`** Companion survey preprint is now available on **[Preprints.org (202612.1878)]({PREPRINT_URL})**. Contributions, missing papers, and venue updates are always welcome via [Issue](.github/ISSUE_TEMPLATE/submit-paper.yml) or [PR](CONTRIBUTING.md).",
        "",
        "## Citation",
        "",
        f"If you find our survey or this curated repository helpful, please consider citing our [companion preprint]({PREPRINT_URL}):",
        "",
        "```bibtex",
        "@article{li2026worldmodels,",
        "  title   = {World Models in LLM-Based Agents: Substrates, Coupling, Consumption, and Evidence},",
        "  author  = {Li, Yishuo and Zhang, Qi and Wang, Cong and Hu, Liang and Ren, Yunfan and Zhu, Lei and Shen, Heng Tao},",
        "  journal = {Preprints},",
        "  year    = {2026},",
        "  note    = {Preprints.org manuscript 202612.1878},",
        f"  url     = {{{PREPRINT_URL}}}",
        "}",
        "```",
        "",
        "---",
        "",
        "## Table of Contents",
        "",
        "- [**Latest Papers** *(Chronological, newest first)*](#latest-papers)",
    ]

    if pending_papers:
        out.append(
            f"  - [**Auto-Triaged — Pending Review** ({len(pending_papers)})](#auto-pending)"
        )
    for y in years_desc:
        out.append(f"  - [**Year {y}** ({len(verified_by_year[y])})](#year-{y})")

    out.extend(
        [
            "- [**Papers by Category** *(Three-Axis Taxonomy)*](#papers-by-category)",
            "  - [**1. Representational Substrates (Axis I)**](#1-representational-substrates-axis-i)",
        ]
    )
    for num, sub_name, sub_anchor, _, _ in SUBSTRATE_ORDER:
        out.append(f"    - [{num} {sub_name} ({fmt_cnt(by_substrate[sub_name])})](#{sub_anchor})")

    out.extend(
        [
            "  - [**2. Coupling Topologies (Axis II)**](#2-coupling-topologies-axis-ii) *(full view: [by_coupling.md](docs/by_coupling.md))*",
            "  - [**3. Agent Consumption Roles (Axis III)**](#3-agent-consumption-roles-axis-iii) *(full view: [by_consumption.md](docs/by_consumption.md))*",
            "  - [**4. Interactive World Domains**](#4-interactive-world-domains) *(full view: [by_domain.md](docs/by_domain.md))*",
            f"  - [**5. Evaluation & Benchmarks** ({fmt_cnt(eval_all)})](#5-evaluation-and-benchmarks)",
            "  - [**6. Related Surveys**](#6-related-surveys)",
            "- [**Data, Analysis & Multi-Axis Views**](#data-analysis-and-multi-axis-views)",
            "- [**Contributing & Auto-Update**](#contributing-and-auto-update)",
            "- [**Star History**](#star-history)",
        ]
    )

    # ============================================================
    # PART 1: LATEST PAPERS (CHRONOLOGICAL — AgenticHealthAI style)
    # ============================================================
    out.extend(
        [
            "",
            "---",
            "",
            "# Latest Papers",
            "",
            f"All **{n_verified} full-text audited papers**"
            + (f" (+ **{n_pending} auto-pending** pinned at top in muted gray)" if n_pending > 0 else "")
            + " sorted chronologically (newest first by `YYYY.MM`). Verified papers follow by year with recent entries expanded by default.",
            "",
        ]
    )

    if pending_papers:
        out.extend(
            [
                '<a id="auto-pending"></a>',
                "",
                f"## Auto-Triaged — Pending Full-Text Review ({len(pending_papers)} papers)",
                "",
                "> Automatically staged by Paper Radar (abstract triage) and rendered in muted gray at the top of every list until maintainers complete full-text PDF verification.",
                "",
            ]
        )
        out.extend(render_chrono_lines(pending_papers, start_idx=1))
        out.append("")

    for y in years_desc:
        grp = sort_chrono(verified_by_year[y])
        out.append(f'<a id="year-{y}"></a>')
        out.append("")
        out.append(f"## Year {y} ({len(grp)} papers)")
        out.append("")
        if y == years_desc[0]:
            # Show newest 2 months directly visible (guaranteed disjoint split)
            max_m = max((extract_date_key(p)[1] for p in grp), default=0)
            cutoff_m = max(1, max_m - 1)
            visible = [p for p in grp if extract_date_key(p)[1] >= cutoff_m]
            if len(visible) < 15:
                visible = grp[:30]
            vis_ids = {p["id"] for p in visible}
            rest = [p for p in grp if p["id"] not in vis_ids]
        elif len(grp) <= 20:
            visible = grp
            rest = []
        else:
            visible = grp[:10]
            rest = grp[10:]

        out.extend(render_chrono_lines(visible, start_idx=1))
        out.append("")
        if rest:
            d_max = fmt_date(rest[0])
            d_min = fmt_date(rest[-1])
            rng = f" ({d_min}–{d_max})" if d_min != d_max else ""
            out.append("<details>")
            out.append(
                f"<summary><strong>View earlier {len(rest)} papers from {y}{rng}</strong></summary>"
            )
            out.append("")
            out.extend(render_chrono_lines(rest, start_idx=len(visible) + 1))
            out.append("")
            out.append("</details>")
            out.append("")

    # ============================================================
    # PART 2: PAPERS BY CATEGORY (THREE-AXIS TAXONOMY)
    # ============================================================
    out.extend(
        [
            "---",
            "",
            "# Papers by Category",
            "",
            f"Complete deduplicated taxonomy view ordered chronologically (newest `YYYY.MM` first within each category). For one-sentence paper summaries inside tables, use the dedicated sub-pages under `docs/` or the [Interactive Web Explorer]({PAGES_URL}).",
            "",
            "## 1. Representational Substrates (Axis I)",
            "",
            "| # | Substrate Family | Papers | Trained<sup>&#42;</sup> | Peer-Reviewed | Jump |",
            "| :---: | :--- | :---: | :---: | :---: | :---: |",
        ]
    )
    for num, sub_name, sub_anchor, _, _ in SUBSTRATE_ORDER:
        grp = by_substrate[sub_name]
        pr = sum(1 for p in grp if not is_pending(p) and p["pub_track"] == "peer_reviewed")
        tr_cnt, tr_pct = SUBSTRATE_TRAINED[sub_name]
        out.append(
            f"| {num} | **{sub_name}** | {fmt_cnt(grp)} | {tr_cnt} ({tr_pct}) | {pr} | [Browse](#{sub_anchor}) |"
        )
    out.extend(
        [
            "",
            f"<sub><sup>&#42;</sup>Within-row share of papers training a world model and peer-reviewed counts strictly reflect the full-text audited core (`{n_trained} / {audit_denom} = {trained_pct:.1f}%`); `(+k)` denotes auto-pending entries pinned at the top of that section.</sub>",
            "",
        ]
    )

    for num, sub_name, sub_anchor, desc, _ in SUBSTRATE_ORDER:
        grp = sort_category(by_substrate[sub_name])
        show_n = len(grp) if len(grp) <= 8 else 6
        visible = grp[:show_n]
        remaining = grp[show_n:]

        out.append(f'<a id="{sub_anchor}"></a>')
        out.append("")
        out.append(f"### {num} {sub_name} ({fmt_cnt(grp)})")
        out.append("")
        out.append(f"*{desc}*")
        out.append("")
        out.extend(render_category_table(visible))
        out.append("")
        if remaining:
            out.append("<details>")
            out.append(
                f"<summary><strong>View earlier {len(remaining)} papers in {sub_name}</strong> ({fmt_cnt(grp)} papers)</summary>"
            )
            out.append("")
            out.extend(render_category_table(remaining))
            out.append("")
            out.append("</details>")
            out.append("")

    # --- 2. Coupling Topologies (Axis II) ---
    out.extend(
        [
            "## 2. Coupling Topologies (Axis II)",
            "",
            "How world model `M_phi` and policy `pi_theta` bind during training and inference. Browse all paper listings with summaries in **[docs/by_coupling.md](docs/by_coupling.md)**.",
            "",
            "| Coupling Topology | Binding | Test-Time WM Cost | Papers | Full List |",
            "| :--- | :---: | :--- | :---: | :---: |",
        ]
    )
    for cname, canchor, binding, _, lat, _, _ in COUPLING_SPECS:
        out.append(
            f"| **{cname}** | {binding} | {lat} | {fmt_cnt(by_coupling[cname])} | [View](docs/by_coupling.md#{canchor}) |"
        )
    out.append("")

    # --- 3. Agent Consumption Roles (Axis III) ---
    out.extend(
        [
            "## 3. Agent Consumption Roles (Axis III)",
            "",
            f"Multi-label classification of the **{n_v_method} audited method systems**"
            + (f" (+ {sum(1 for p in pending_papers if p['scope_group'] == 'method_system')} auto-pending)" if any(p["scope_group"] == "method_system" for p in pending_papers) else "")
            + " by which agent computation predictions rewrite. Browse full listings in **[docs/by_consumption.md](docs/by_consumption.md)**.",
            "",
            "| Consumption Pathway | Active Systems | What Predictions Rewrite | Full List |",
            "| :--- | :---: | :--- | :---: |",
        ]
    )
    for pname, panchor, pdesc in CONSUMPTION_SPECS:
        out.append(
            f"| **{pname}** | {fmt_cnt(by_consumption[pname])} | {pdesc} | [View](docs/by_consumption.md#{panchor}) |"
        )
    out.append("")

    # --- 4. Interactive World Domains ---
    out.extend(
        [
            "## 4. Interactive World Domains",
            "",
            f"Browse all **{n_verified} audited papers**"
            + (f" (+ {n_pending} auto-pending)" if n_pending > 0 else "")
            + " grouped by application domain in **[docs/by_domain.md](docs/by_domain.md)**.",
            "",
            "| Macro Regime | Domain | Papers | Trained<sup>&#42;</sup> | `V / I / S` | Full List |",
            "| :--- | :--- | :---: | :---: | :---: | :---: |",
        ]
    )
    for dom_name, (dgroup, _, _) in DOMAIN_META.items():
        grp = by_domain[dom_name]
        tr_cnt, tr_pct, vis = DOMAIN_TRAINED_AND_VIS[dom_name]
        out.append(
            f"| {dgroup} | **{dom_name}** | {fmt_cnt(grp)} | {tr_cnt} ({tr_pct}) | {vis} | [View](docs/by_domain.md#{slugify_anchor(dom_name)}) |"
        )
    out.extend(
        [
            "",
            "<sub><sup>&#42;</sup>Within-row trained-WM share strictly reflects the full-text audited core (`(+k)` = auto-pending). `V / I / S` = Verifiability / Irreversibility / Stochasticity (`●` high, `◐` moderate, `–` low; <sup>†</sup>clinical/wet-lab irreversible, offline ML routing reversible).</sub>",
            "",
        ]
    )

    # --- 5. Evaluation & Benchmarks ---
    latest_evals = sort_chrono(eval_all)[:10]
    out.extend(
        [
            '<a id="5-evaluation-and-benchmarks"></a>',
            "",
            "## 5. Evaluation and Benchmarks",
            "",
            f"Latest 10 of **{fmt_cnt(eval_all)} dedicated evaluation & probing studies** (testing open-loop fidelity, consumer utilization, compute-matched utility, and OOD transfer). See the full list in **[docs/by_consumption.md](docs/by_consumption.md#evaluation-benchmarks-and-probes)** and failure/rigor audits in **[docs/survey_analysis.md](docs/survey_analysis.md)**.",
            "",
            "| Benchmark / Audit | Venue | Date | Eval Role | Link |",
            "| :--- | :--- | :---: | :--- | :---: |",
        ]
    )
    for p in latest_evals:
        role_txt = ROLE_LABELS.get(p["eval_role"], p["eval_role"])
        if is_pending(p):
            out.append(
                f"| {fmt_title_bold(p)} | {fmt_muted_md(fmt_venue_short(p['venue']))} | "
                f"{fmt_muted_md(fmt_date(p))} | {fmt_muted_md(role_txt)} | {fmt_link_short(p)} |"
            )
        else:
            out.append(
                f"| {fmt_title_bold(p)} | {fmt_venue_short(p['venue'])} | "
                f"{fmt_date(p)} | {role_txt} | {fmt_link_short(p)} |"
            )
    out.append("")

    # --- 6. Related Surveys ---
    out.extend(
        [
            "## 6. Related Surveys",
            "",
            "Structured 10-column coverage comparison (generated from [`data/surveys.json`](data/surveys.json)).",
            "",
        ]
    )
    out.extend(render_table1_matrix(surveys_data))

    # --- Data, Analysis & Multi-Axis Views ---
    out.extend(
        [
            "---",
            "",
            '<a id="data-analysis-and-multi-axis-views"></a>',
            "",
            "## Data, Analysis & Multi-Axis Views",
            "",
            "| Resource | Description |",
            "| :--- | :--- |",
            f"| **[Interactive Web Explorer]({PAGES_URL})** (`docs/index.html`) | Search full summaries, filter across all axes/domains/years, copy BibTeX |",
            f"| **[`data/papers.json`](data/papers.json)** ([schema](data/schema.json)) | Machine-readable living list of {n_verified} full-text verified"
            + (f" (+ {n_pending} auto-pending)" if n_pending > 0 else "")
            + " papers with 3-axis labels & summaries |",
            f"| **[`data/transfer_audit_151.json`](data/transfer_audit_151.json)** | {n_configs} deduplicated mechanism configurations (618 placements, 28 families; `N = {audit_denom}` full-text audited corpus) |",
            "| **[`data/surveys.json`](data/surveys.json)** | Structured related-surveys comparison table |",
            "| **[`docs/survey_analysis.md`](docs/survey_analysis.md)** | Taxonomy diagram, 4-check rigor audit, 5 failure regimes, and transfer analysis |",
            "| **[`docs/taxonomy.md`](docs/taxonomy.md)** | Formal POMDP definitions, inclusion criteria, equations, and 6 open frontiers |",
            f"| **[`docs/by_domain.md`](docs/by_domain.md)** | Full {fmt_cnt(papers)}-paper tables with summaries grouped by application domain |",
            f"| **[`docs/by_coupling.md`](docs/by_coupling.md)** | Full {fmt_cnt(papers)}-paper tables with summaries grouped by coupling topology |",
            f"| **[`docs/by_consumption.md`](docs/by_consumption.md)** | Multi-label method pathways ({fmt_cnt([p for p in papers if p['scope_group'] == 'method_system'])}) + {fmt_cnt(eval_all)} dedicated evaluation studies |",
            "",
            '<a id="contributing-and-auto-update"></a>',
            "",
            "## Contributing & Auto-Update",
            "",
            "Contributions of new empirical papers, missing links, or peer-reviewed venue updates are warmly welcome:",
            "",
            "- **No-Code Submission:** Open a [Paper Submission Issue](.github/ISSUE_TEMPLATE/submit-paper.yml).",
            "- **Pull Request:** Add one entry to [`data/papers.json`](data/papers.json), then run `python -X utf8 scripts/build_readme.py` and `python -X utf8 scripts/validate_data.py`. See **[CONTRIBUTING.md](CONTRIBUTING.md)**.",
            "- **Daily LLM Paper Radar (08:47 BJT):** Powered by [`scripts/llm_paper_triage.py`](scripts/llm_paper_triage.py) + [`.github/workflows/agent-paper-radar.yml`](.github/workflows/agent-paper-radar.yml), auto-syncing validated new papers directly to `main` pinned at the top of each list in muted gray (`[Auto-Pending]`) until maintainer full-text verification (architecture: [docs/auto_update_architecture.md](docs/auto_update_architecture.md)).",
            "",
            "## Star History",
            "",
            f'<a href="https://www.star-history.com/#{REPO_SLUG}&Date">',
            " <picture>",
            f'   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos={REPO_SLUG}&type=Date&theme=dark" />',
            f'   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos={REPO_SLUG}&type=Date" />',
            f'   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos={REPO_SLUG}&type=Date" width="85%" />',
            " </picture>",
            "</a>",
            "",
            "---",
            "",
            '<div align="center">',
            'Released under the <a href="LICENSE">MIT License</a> | Generated deterministically from <code>data/papers.json</code>',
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
        "# Papers by Interactive World Domain",
        "",
        f"Complete **{fmt_cnt(papers)}-paper catalog** grouped by application domain (cutoff `{meta['corpus_cutoff']}`; `(+k)` = auto-pending awaiting full-text verification), with one-sentence summaries. Return to [README.md](../README.md) or browse in the [Interactive Web Explorer]({PAGES_URL}).",
        "",
        "## Quick Navigation",
        "",
    ]

    for dgroup in DOMAIN_GROUP_ORDER:
        doms = [d for d, (g, _, _) in DOMAIN_META.items() if g == dgroup]
        items = " | ".join(f"[{d}](#{slugify_anchor(d)}) ({fmt_cnt(by_domain[d])})" for d in doms)
        out.append(f"- **{dgroup}:** {items}")
    out.append("")

    for dgroup in DOMAIN_GROUP_ORDER:
        doms = [d for d, (g, _, _) in DOMAIN_META.items() if g == dgroup]
        group_all = [p for d in doms for p in by_domain[d]]
        out.append(f"## {dgroup} ({fmt_cnt(group_all)} papers)")
        out.append("")
        for d in doms:
            _, dom_subs, bottleneck = DOMAIN_META[d]
            grp = sort_category(by_domain[d])
            tr_cnt, tr_pct, vis = DOMAIN_TRAINED_AND_VIS[d]
            out.append(f'<a id="{slugify_anchor(d)}"></a>')
            out.append("")
            out.append(f"### {d} ({fmt_cnt(grp)} papers)")
            out.append("")
            out.append(
                f"> **Trained WMs:** {tr_cnt} ({tr_pct}) | **V / I / S:** {vis} | **Dominant Substrates:** {dom_subs} | **Bottleneck:** {bottleneck}"
            )
            out.append("")
            out.extend(render_detailed_table(grp, mode="domain"))
            out.append("")

    return "\n".join(out)


def generate_by_coupling(data: dict[str, Any]) -> str:
    papers: list[dict[str, Any]] = data["papers"]
    meta = data["metadata"]
    by_coupling: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for p in papers:
        by_coupling[p["axis2_coupling"]].append(p)

    out: list[str] = [
        "<!-- AUTO-GENERATED FILE: Do not edit docs/by_coupling.md manually. Edit data/papers.json and run `python scripts/build_readme.py`. -->",
        "",
        "# Papers by Coupling Topology (Axis II)",
        "",
        f"Complete **{fmt_cnt(papers)}-paper catalog** grouped by how world model `M_phi` and host policy `pi_theta` are bound (cutoff `{meta['corpus_cutoff']}`; `(+k)` = auto-pending). Return to [README.md](../README.md) or open the [Interactive Web Explorer]({PAGES_URL}).",
        "",
        "| Coupling Topology | Parameter Binding | Modularity | Test-Time WM Cost | Attribution | Papers | Jump |",
        "| :--- | :---: | :---: | :--- | :--- | :---: | :---: |",
    ]
    for cname, canchor, binding, mod, lat, attr, _ in COUPLING_SPECS:
        out.append(
            f"| **{cname}** | {binding} | {mod} | {lat} | {attr} | {fmt_cnt(by_coupling[cname])} | [Browse](#{canchor}) |"
        )
    out.append("")

    for cname, canchor, binding, _, _, _, desc in COUPLING_SPECS:
        grp = sort_category(by_coupling[cname])
        out.append(f'<a id="{canchor}"></a>')
        out.append("")
        out.append(f"## {cname} ({fmt_cnt(grp)} papers)")
        out.append("")
        out.append(f"> **Binding:** {binding} | {desc}")
        out.append("")
        out.extend(render_detailed_table(grp, mode="coupling"))
        out.append("")

    return "\n".join(out)


def generate_by_consumption(data: dict[str, Any]) -> str:
    papers: list[dict[str, Any]] = data["papers"]
    meta = data["metadata"]
    by_consumption: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for p in papers:
        for c in p["axis3_consumption"]:
            by_consumption[c].append(p)
    method_all = [p for p in papers if p["scope_group"] == "method_system"]
    eval_only = sort_category([p for p in papers if p["scope_group"] == "evaluation_study"])

    out: list[str] = [
        "<!-- AUTO-GENERATED FILE: Do not edit docs/by_consumption.md manually. Edit data/papers.json and run `python scripts/build_readme.py`. -->",
        "",
        "# Papers by Agent Consumption Role (Axis III) & Evaluation",
        "",
        f"Multi-label view of **{fmt_cnt(method_all)} method systems** plus **{fmt_cnt(eval_only)} dedicated evaluation & probing studies** (cutoff `{meta['corpus_cutoff']}`; `(+k)` = auto-pending). Multi-role systems appear under every pathway they activate. Return to [README.md](../README.md) or open the [Interactive Web Explorer]({PAGES_URL}).",
        "",
        "## Quick Navigation",
        "",
    ]
    for pname, panchor, _ in CONSUMPTION_SPECS:
        out.append(f"- [**{pname}**](#{panchor}) ({fmt_cnt(by_consumption[pname])} active papers)")
    out.append(f"- [**Evaluation, Benchmarks & Probes**](#evaluation-benchmarks-and-probes) ({fmt_cnt(eval_only)} dedicated studies)")
    out.append("")

    for pname, panchor, pdesc in CONSUMPTION_SPECS:
        grp = sort_category(by_consumption[pname])
        out.append(f'<a id="{panchor}"></a>')
        out.append("")
        out.append(f"## {pname} ({fmt_cnt(grp)} papers)")
        out.append("")
        out.append(f"> {pdesc}")
        out.append("")
        out.extend(render_detailed_table(grp, mode="consumption"))
        out.append("")

    out.extend(
        [
            '<a id="evaluation-benchmarks-and-probes"></a>',
            "",
            f"## Evaluation, Benchmarks & Probes ({fmt_cnt(eval_only)} dedicated studies)",
            "",
            "> Diagnostic benchmarks, intrinsic probes, closed-loop fidelity–utility audits, WM-as-testbed evaluations, and safety red-teaming suites.",
            "",
            "| Date | Paper | Venue | Eval Role | Key Finding | Link |",
            "| :---: | :--- | :--- | :--- | :--- | :---: |",
        ]
    )
    for p in eval_only:
        role_txt = ROLE_LABELS.get(p["eval_role"], p["eval_role"])
        if is_pending(p):
            out.append(
                f"| {fmt_muted_md(fmt_date(p))} | {fmt_title_bold(p)} | {fmt_muted_md(fmt_venue_short(p['venue']))} | "
                f"{fmt_muted_md(role_txt)} | {fmt_muted_md(p['summary'])} | {fmt_link_short(p)} |"
            )
        else:
            out.append(
                f"| {fmt_date(p)} | {fmt_title_bold(p)} | {fmt_venue_short(p['venue'])} | "
                f"{role_txt} | {md_escape(p['summary'])} | {fmt_link_short(p)} |"
            )
    out.append("")

    return "\n".join(out)


def generate_survey_analysis(
    data: dict[str, Any],
    surveys_data: dict[str, Any],
    transfer_data: dict[str, Any] | None = None,
) -> str:
    if transfer_data is None and TRANSFER_PATH.exists():
        transfer_data = json.loads(TRANSFER_PATH.read_text(encoding="utf-8"))

    papers = [p for p in data["papers"] if not is_pending(p)]
    meta = data["metadata"]
    total = len(papers)
    n_method = sum(1 for p in papers if p["scope_group"] == "method_system")
    n_eval = sum(1 for p in papers if p["scope_group"] == "evaluation_study")
    n_trained = int(meta.get("trained_world_models", 218))
    n_nontext = sum(1 for p in papers if p["axis1_substrate"] in NON_TEXT_SUBSTRATES)
    n_pix = sum(1 for p in papers if p["axis1_substrate"] == "Pixel / Video Rollouts")
    n_3d = sum(1 for p in papers if p["axis1_substrate"] == "3D / Active-View / Physics")
    n_lat = sum(1 for p in papers if p["axis1_substrate"] == "Latent & Visual Features")
    n_verified_nt = sum(1 for p in papers if p.get("non_text_verified"))

    out: list[str] = [
        "<!-- AUTO-GENERATED FILE: Do not edit docs/survey_analysis.md manually. Edit data/papers.json and run `python scripts/build_readme.py`. -->",
        "",
        "# Quantitative Corpus Audit, Failure Regimes & Transferability",
        "",
        f"Detailed figures and empirical findings accompanying our **{total}-paper full-text audited corpus** (`{n_method}` method systems + `{n_eval}` evaluation studies; frozen manuscript snapshot: `N = 441` through `2026-12-09`). Automated Paper Radar additions (`auto_pending`) update only the paper listings and are folded into this full-text audit during periodic maintainer verification. For formal POMDP definitions and equations, see [taxonomy.md](taxonomy.md). Return to [README.md](../README.md).",
        "",
        "---",
        "",
        "## 1. Multi-Label Three-Axis Taxonomy Architecture",
        "",
        '<p align="center">',
        '  <img src="../assets/taxonomy.png" alt="Three-axis taxonomy and routing architecture" width="90%"/>',
        "</p>",
        '<p align="center"><em>Three orthogonal mechanism axes (left), cross-axis routing of WebDreamer, MENSA, VLMPC, WorldVLA, and PaW/AAWM (right), and separated evaluation and world-regime audits (bottom).</em></p>',
        "",
        f"- **Non-Text Substrates vs. Conservative Method Tag:** The full-text audited corpus counts **`{n_nontext}`** studies whose primary substrate is non-text (`{n_pix}` Pixel/Video + `{n_3d}` 3D/Physics + `{n_lat}` Latent). Within those, **`{n_verified_nt}`** carry the conservative `non_text_verified` method tag in `data/papers.json` (excluding diagnostic video benchmarks and non-visual text latents).",
        f"- **Trained World Models:** **`{n_trained} / {total}` (`{100.0 * n_trained / total:.1f}%`)** train a dedicated world model or auxiliary dynamics objective.",
        "",
        "---",
        "",
        "## 2. Four-Stage Attribution Chain & Failure Regimes",
        "",
        "`Stage 1: Intrinsic Fidelity (62.0%)` → `Stage 2: Consumer Utilization (Report–Action Gap)` → `Stage 3: Compute-Matched Utility (89.8%)` → `Stage 4: Cross-Dynamics Transfer (66.3% OOD splits)`",
        "",
        '<p align="center">',
        '  <img src="../assets/attribution_failures.png" alt="Attribution chain, rigor score distribution, and empirical failure modes" width="96%"/>',
        "</p>",
        '<p align="center"><em>Figure reflects the frozen manuscript snapshot (<code>N = 441</code> through <code>2026-12-09</code>); tables below reflect the live <code>N = 460</code> full-text corpus through <code>2026-12-16</code>.</em></p>',
        "",
        "### Four-Check Methodological Rigor Audit",
        "",
        f"| Rigor Check (`0–4` Score) | Method Systems (`n = {n_method}`) | Full Corpus (`N = {total}`) |",
        "| :--- | :---: | :---: |",
        "| Paired intrinsic fidelity + downstream utility (`both_layers`) | 216 (55.7%) | 242 (52.6%) |",
        "| Oracle upper-bound control (`oracle_upper_bound`) | 98 (25.3%) | 122 (26.5%) |",
        "| Compute / cost accounting mention (`cost_accounting`) | 256 (66.0%) | 294 (63.9%) |",
        "| Multi-seed variance or significance test (`stats_rigor`) | 173 (44.6%) | 213 (46.3%) |",
        "| **Passes all 4 checks (`4 / 4`)** | **35 (9.0%)** | **43 (9.3%)** |",
        "",
        "Peer-reviewed (`n = 183`, mean `1.80/4`) vs. preprints (`n = 277`, mean `1.95/4`): Mann–Whitney `U = 23,624.5, p = 0.204` (within 2026: `2.02` vs. `2.03`, `p = 0.963`; all yearly `p >= 0.59`).",
        "",
        f"### Five Recurring Degradation Regimes (Multi-Label, `N = {total}`)",
        "",
        "Across the living corpus, **436 papers (`94.8%`)** report empirical negative results and **23** note qualitative caveats (**459** overall):",
        "",
        "| Degradation Regime | Multi-Label Counts | Core Failure Mechanism |",
        "| :--- | :--- | :--- |",
        "| **Compute, Latency, and Context Overhead** | `102` (22.2%) | Branching lookahead & verbose rollouts saturate budgets; single most frequent failure |",
        "| **Hallucination, Illegal Transitions, and Coverage Gaps** | Halluc.: `83` (18.0%); Low cov.: `39` (8.5%) | Fabricated UI widgets, error-path optimism bias, omitted rare rules |",
        "| **Rollout Drift, Decay, OOD Shift, and Staleness** | Drift: `89` (19.3%); OOD: `80` (17.4%); Decay: `76` (16.5%); Staleness: `11` (2.4%) | Recursive rollout compounding, belief inertia, non-stationary shift |",
        "| **Counter-Intuitive Degradation and Training Collapse** | Collapse: `78` (17.0%); Perf. drop: `75` (16.3%) | Reward hacking, under-budgeted latent refinement, host forecast misuse |",
        "| **Judge Bias and Oracle Reliance** | Judge bias: `59` (12.8%); Oracle: `56` (12.2%) | Fragile LLM-as-Judge compliance bias, privileged resets, ground-truth state leaks |",
        "",
        "---",
        "",
        "## 3. Domain Profiles & 151-Configuration Transferability Audit",
        "",
        '<p align="center">',
        '  <img src="../assets/domains_transfer.png" alt="Domain structural profile and transferability audit" width="96%"/>',
        "</p>",
        '<p align="center"><em>Figure reflects the frozen manuscript snapshot (<code>N = 441</code>, 147 configs); live 151-configuration table below is generated directly from <code>data/transfer_audit_151.json</code>.</em></p>',
        "",
    ]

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
                f"Released in [`data/transfer_audit_151.json`](../data/transfer_audit_151.json), aggregating **`{transfer_data['total_role_placements']}` role placements** (`{transfer_data['method_system_placements']}` method + `{transfer_data['evaluation_study_placements']}` eval) across **`{transfer_data['unique_mechanism_families']}` mechanism families** into **`{n_cfg}` deduplicated configurations**:",
                "",
                "| Audit Dimension | Category | Count | Share | Interpretation |",
                "| :--- | :--- | :---: | :---: | :--- |",
                f"| **Interface Generality** | General (`G`) | **{n_gen}** | {100.0 * n_gen / n_cfg:.1f}% | Reusable role schema (ranking, VoC gating, risk vetting) |",
                f"| **Interface Generality** | Conditional (`C`) | **{n_cond}** | {100.0 * n_cond / n_cfg:.1f}% | Depends on domain-specific substrate/physics structure |",
                f"| **Cross-Backend Binding** | Single-Backend Locked | **{n_lock}** | {100.0 * n_lock / n_cfg:.1f}% | Explicitly bound to one simulator or domain engine |",
                f"| **Cross-Backend Binding** | Cross-Backend Untested | **{n_untest}** | {100.0 * n_untest / n_cfg:.1f}% | No certified evaluation under altered transition dynamics/engines |",
                "| **Cross-Backend Binding** | Certified Cross-Engine | **0** | 0.0% | Interface reuse remains conflated with dynamics generalization |",
                "",
            ]
        )

    out.extend(
        [
            "---",
            "",
            "## 4. Related Surveys Coverage Matrix",
            "",
        ]
    )
    out.extend(render_table1_matrix(surveys_data))

    return "\n".join(out)


def generate_all(
    data: dict[str, Any],
    surveys_data: dict[str, Any],
    transfer_data: dict[str, Any] | None = None,
) -> dict[Path, str]:
    if transfer_data is None and TRANSFER_PATH.exists():
        transfer_data = json.loads(TRANSFER_PATH.read_text(encoding="utf-8"))
    return {
        README_PATH: generate_readme(data, surveys_data, transfer_data),
        BY_DOMAIN_PATH: generate_by_domain(data),
        BY_COUPLING_PATH: generate_by_coupling(data),
        BY_CONSUMPTION_PATH: generate_by_consumption(data),
        SURVEY_ANALYSIS_PATH: generate_survey_analysis(data, surveys_data, transfer_data),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build README.md and docs/*.md views from data/papers.json."
    )
    parser.add_argument("--papers", type=Path, default=PAPERS_PATH)
    parser.add_argument("--surveys", type=Path, default=SURVEYS_PATH)
    parser.add_argument("--transfer", type=Path, default=TRANSFER_PATH)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check whether all generated Markdown files are in sync without writing.",
    )
    args = parser.parse_args()

    data = json.loads(args.papers.read_text(encoding="utf-8"))
    surveys_data = json.loads(args.surveys.read_text(encoding="utf-8"))
    transfer_data = (
        json.loads(args.transfer.read_text(encoding="utf-8"))
        if args.transfer.exists()
        else None
    )

    outputs = generate_all(data, surveys_data, transfer_data)

    if args.check:
        stale = []
        for path, expected in outputs.items():
            if not path.exists() or path.read_text(encoding="utf-8") != expected:
                stale.append(str(path.relative_to(REPO_ROOT)))
        if stale:
            print(f"ERROR: Generated files out of sync: {', '.join(stale)}", file=sys.stderr)
            print("Run `python -X utf8 scripts/build_readme.py` to regenerate.", file=sys.stderr)
            return 1
        print(f"OK: All {len(outputs)} generated Markdown files are strictly in sync.")
        return 0

    parts = []
    for path, content in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
        parts.append(f"{path.relative_to(REPO_ROOT)} ({len(content.encode('utf-8')) / 1024:.1f} KB)")

    print(f"Generated {len(outputs)} files from {len(data['papers'])} papers: " + ", ".join(parts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
