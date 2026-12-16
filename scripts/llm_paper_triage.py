#!/usr/bin/env python3
"""LLM-Assisted Paper Screening & 3-Axis Coding Pipeline ("Paper Radar").

Fetches recent candidates from the arXiv Atom API and HuggingFace Daily Papers,
deduplicates deterministically against data/papers.json, screens each candidate
with an LLM (OpenAI-compatible / Gemini / Anthropic) against the survey's two
operational inclusion criteria, verifies arXiv metadata deterministically to
prevent hallucination, updates data/papers.json, and invokes build_readme.py.

Designed to run inside `.github/workflows/agent-paper-radar.yml` and open a
human-reviewed Draft Pull Request (never pushing unreviewed entries to main).

Zero external pip dependencies: uses Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
PAPERS_PATH = REPO_ROOT / "data" / "papers.json"
SCHEMA_PATH = REPO_ROOT / "data" / "schema.json"

ARXIV_API_URL = "https://export.arxiv.org/api/query"
HF_DAILY_URL = "https://huggingface.co/api/daily_papers"

# Broad recall query (precision is enforced downstream by the criteria-grounded LLM)
DEFAULT_ARXIV_QUERY = (
    '(cat:cs.AI OR cat:cs.CL OR cat:cs.CV OR cat:cs.RO OR cat:cs.LG) AND '
    '("world model" OR "world models" OR "world-model" OR "world-models" OR "world modeling" '
    'OR "environment simulator" OR "mental simulation" OR "predictive guardrail") AND '
    '("LLM" OR "VLM" OR "language model" OR "vision-language" OR "agent" OR "agents")'
)

AXIS1_ENUM = [
    "Natural Language & DOM Observations",
    "Structured Text & Schemas",
    "State Deltas",
    "Symbolic Graphs",
    "Explicit Belief Carriers",
    "Executable Code & PDDL",
    "Pixel / Video Rollouts",
    "3D / Active-View / Physics",
    "Latent & Visual Features",
    "Prompt-Only Implicit Probes",
]

AXIS2_ENUM = [
    "Decoupled External Engine",
    "Shared-Backbone Loop",
    "Deployment-Free Internalized",
    "Hybrid / Co-Evolution",
]

AXIS3_ENUM = [
    "Epistemic Grounding & Retrieval",
    "Deliberative Foresight & Search",
    "Safety Guardrails & Recovery",
    "Training, Surrogate RL & Co-Evolution",
    "Evaluation, Benchmarks & Probes",
]

DOMAIN_TO_GROUP = {
    "Web / GUI / OS": "Digital & Software-Mediated Worlds",
    "Code / SWE / Tools": "Digital & Software-Mediated Worlds",
    "Games & Long-Horizon Planning": "Digital & Software-Mediated Worlds",
    "Embodied Robotics & VLN": "Physical & Embodied Worlds",
    "Autonomous Driving": "Physical & Embodied Worlds",
    "Social & User Simulation": "Social, Interactive-User & Scientific Worlds",
    "Scientific & Clinical": "Social, Interactive-User & Scientific Worlds",
    "General Benchmarks & Cross-Domain": "General Benchmarks & Cross-Domain",
}

EVAL_ROLE_ENUM = [
    "none",
    "intrinsic_probe",
    "closed_loop_utility",
    "wm_as_testbed",
    "security_failure_audit",
]

SYSTEM_PROMPT = f"""You are a rigorous academic screening and coding agent for the ACM Computing Surveys companion repository:
"World Models in LLM-Based Agents: Substrates, Coupling, Consumption, and Evidence".

Apply our TWO JOINT OPERATIONAL INCLUSION CRITERIA strictly:
1. Substantive LLM/VLM Agent Host (pi_theta): An LLM or VLM handles state interpretation, planning, action selection, or policy learning.
   - REJECT classical non-LLM RL / MuJoCo / Atari controllers without an LLM/VLM host.
   - REJECT host-less video/3D world generators (e.g., pure text-to-video generation benchmarks) unless explicitly coupled to an LLM/VLM planning, control, or agent-evaluation loop.
2. Actionable World Modeling (M_phi): A runtime module or predictive training objective maintains a representation of latent state (H=0), action-conditioned transitions (H>=1), adaptive actors, or executable laws supporting control, safety gating, trajectory synthesis, weight internalization, or dynamics evaluation.
   - REJECT static RAG / episodic memory papers unless augmented with explicit transition graphs or forecast-driven retrieval.
   - REJECT standard policies / VLA models unless trained with explicit predictive dynamics or world-action objectives.
   - REJECT offline environment-factory / data-synthesis pipelines with no agent world-model consumer loop.
   - REJECT pure opinion pieces, position papers without empirical experiments, or surveys (surveys are tracked separately in data/surveys.json).

Return ONLY a valid JSON object matching this exact schema (no markdown code fences):
{{
  "decision": "accept" | "reject",
  "confidence": 0.0 to 1.0,
  "rationale": "1-2 concise sentences citing exact evidence from title/abstract against both inclusion criteria.",
  "short_name": "System or benchmark acronym if clearly named (<=28 chars), else empty string",
  "scope_group": "method_system" | "evaluation_study",
  "non_text_verified": true | false,
  "axis1_substrate": one of {json.dumps(AXIS1_ENUM)},
  "axis2_coupling": one of {json.dumps(AXIS2_ENUM)},
  "axis3_consumption": non-empty array of unique strings from {json.dumps(AXIS3_ENUM)} (use ONLY ["Evaluation, Benchmarks & Probes"] if scope_group == "evaluation_study"),
  "domain": one of {json.dumps(list(DOMAIN_TO_GROUP.keys()))},
  "eval_role": one of {json.dumps(EVAL_ROLE_ENUM)},
  "summary": "Single crisp English sentence (30-195 chars, NO '|' characters, NO newlines) summarizing the core contribution."
}}
"""


def norm_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (title or "").lower())


def strip_arxiv_version(arxiv_id: str) -> str:
    return re.sub(r"v\d+$", "", (arxiv_id or "").strip())


def load_existing_index(papers_path: Path) -> tuple[dict[str, Any], set[str], set[str], set[str]]:
    data = json.loads(papers_path.read_text(encoding="utf-8"))
    arxiv_ids: set[str] = set()
    dois: set[str] = set()
    titles: set[str] = set()
    for p in data.get("papers", []):
        if p.get("arxiv_id"):
            arxiv_ids.add(strip_arxiv_version(p["arxiv_id"]))
        if p.get("id", "").startswith("arxiv:"):
            arxiv_ids.add(strip_arxiv_version(p["id"].split(":", 1)[1]))
        if p.get("doi"):
            dois.add(p["doi"].lower().strip())
        titles.add(norm_title(p.get("title", "")))
    return data, arxiv_ids, dois, titles


def http_get_text(url: str, timeout: int = 25) -> str:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Awesome-World-Models-for-LLM-Agents/1.0 (Academic Research Radar)"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def parse_arxiv_atom(xml_text: str) -> list[dict[str, Any]]:
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    root = ET.fromstring(xml_text)
    items: list[dict[str, Any]] = []
    for entry in root.findall("atom:entry", ns):
        raw_id = (entry.findtext("atom:id", default="", namespaces=ns) or "").strip()
        m = re.search(r"(\d{4}\.\d{4,5})(v\d+)?$", raw_id)
        if not m:
            continue
        arxiv_id = m.group(1)
        title = re.sub(r"\s+", " ", (entry.findtext("atom:title", default="", namespaces=ns) or "").strip())
        abstract = re.sub(r"\s+", " ", (entry.findtext("atom:summary", default="", namespaces=ns) or "").strip())
        published = (entry.findtext("atom:published", default="", namespaces=ns) or "").strip()
        year = int(published[:4]) if len(published) >= 4 and published[:4].isdigit() else dt.date.today().year
        authors = [
            re.sub(r"\s+", " ", (a.findtext("atom:name", default="", namespaces=ns) or "").strip())
            for a in entry.findall("atom:author", ns)
        ]
        authors = [a for a in authors if a] or ["Unknown Author"]
        items.append(
            {
                "source": "arxiv",
                "arxiv_id": arxiv_id,
                "title": title,
                "authors": authors,
                "year": year,
                "published": published[:10],
                "abstract": abstract,
                "url": f"https://arxiv.org/abs/{arxiv_id}",
            }
        )
    return items


def fetch_arxiv_candidates(query: str, max_results: int, days: int) -> list[dict[str, Any]]:
    params = urllib.parse.urlencode(
        {
            "search_query": query,
            "start": 0,
            "max_results": max_results,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
        }
    )
    xml_text = http_get_text(f"{ARXIV_API_URL}?{params}")
    entries = parse_arxiv_atom(xml_text)
    cutoff = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    return [e for e in entries if not e["published"] or e["published"] >= cutoff]


def fetch_hf_daily_candidates() -> list[dict[str, Any]]:
    try:
        raw = json.loads(http_get_text(HF_DAILY_URL))
    except (urllib.error.URLError, json.JSONDecodeError):
        return []
    wm_pat = re.compile(
        r"\b(world[- ]models?|world[- ]modeling|environment simulator|mental simulation|predictive guardrail)\b",
        re.I,
    )
    agent_pat = re.compile(r"\b(llm|vlm|language model|vision-language|agent|agents)\b", re.I)
    out: list[dict[str, Any]] = []
    for row in raw if isinstance(raw, list) else []:
        paper = row.get("paper") or {}
        arxiv_id = strip_arxiv_version(str(paper.get("id") or ""))
        if not re.match(r"^\d{4}\.\d{4,5}$", arxiv_id):
            continue
        title = re.sub(r"\s+", " ", (paper.get("title") or "").strip())
        abstract = re.sub(r"\s+", " ", (paper.get("summary") or "").strip())
        blob = f"{title} {abstract}"
        if wm_pat.search(blob) and agent_pat.search(blob):
            out.append(
                {
                    "source": "huggingface_daily",
                    "arxiv_id": arxiv_id,
                    "title": title,
                    "authors": [a.get("name", "") for a in (paper.get("authors") or []) if isinstance(a, dict) and a.get("name")],
                    "year": dt.date.today().year,
                    "published": (paper.get("publishedAt") or "")[:10],
                    "abstract": abstract,
                    "url": f"https://arxiv.org/abs/{arxiv_id}",
                }
            )
    return out


def verify_arxiv_metadata(arxiv_id: str) -> dict[str, Any] | None:
    """Deterministically verify canonical title, authors, year, and URL against arXiv Atom API."""
    clean_id = strip_arxiv_version(arxiv_id)
    if not re.match(r"^\d{4}\.\d{4,5}$", clean_id):
        return None
    xml_text = http_get_text(f"{ARXIV_API_URL}?id_list={urllib.parse.quote(clean_id)}")
    parsed = parse_arxiv_atom(xml_text)
    for item in parsed:
        if item["arxiv_id"] == clean_id:
            return item
    return None


def deduplicate_candidates(
    candidates: list[dict[str, Any]],
    existing_arxiv: set[str],
    existing_titles: set[str],
) -> tuple[list[dict[str, Any]], int]:
    unique: list[dict[str, Any]] = []
    seen_arx = set(existing_arxiv)
    seen_titles = set(existing_titles)
    skipped = 0
    for c in candidates:
        arx = strip_arxiv_version(c.get("arxiv_id", ""))
        nt = norm_title(c.get("title", ""))
        if (arx and arx in seen_arx) or (nt and nt in seen_titles):
            skipped += 1
            continue
        if arx:
            seen_arx.add(arx)
        if nt:
            seen_titles.add(nt)
        unique.append(c)
    return unique, skipped


def _post_json(url: str, payload: dict[str, Any], headers: dict[str, str], timeout: int = 180) -> dict[str, Any]:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _build_reasoning_variants(provider: str, model: str, effort: str) -> list[dict[str, Any]]:
    """Return ordered payload option dicts from highest requested thinking/reasoning down to safe standard fallback."""
    eff = (effort or "max").lower().strip()
    if eff in {"none", "off", "0", "false", ""}:
        return [{"mode": "standard"}]

    if provider == "openai":
        ml = model.lower()
        # Try xhigh only on GPT-5.2+ / codex models or explicit xhigh; always fallback cleanly to high -> standard.
        efforts: list[str] = []
        if eff == "xhigh" or (eff == "max" and re.search(r"gpt-5\.[2-9]|codex", ml)):
            efforts.extend(["xhigh", "high"])
        elif eff in {"max", "high"}:
            efforts.append("high")
        elif eff in {"medium", "low"}:
            efforts.append(eff)
        else:
            efforts.append("high")
        variants = [{"mode": "reasoning", "reasoning_effort": e} for e in dict.fromkeys(efforts)]
        variants.append({"mode": "standard"})
        return variants

    if provider == "gemini":
        ml = model.lower()
        if re.search(r"gemini-3", ml):
            lvl = {"max": "HIGH", "high": "HIGH", "medium": "MEDIUM", "low": "LOW"}.get(eff, "HIGH")
            return [
                {"mode": "thinking_level", "thinkingLevel": lvl},
                {"mode": "standard"},
            ]
        # Gemini 2.5 Flash (max 24576) / Gemini 2.5 Pro (max 32768)
        cap = 32768 if "pro" in ml else 24576
        budget = {"max": cap, "high": min(16384, cap), "medium": 8192, "low": 2048}.get(eff, cap)
        return [
            {"mode": "thinking_budget", "thinkingBudget": budget},
            {"mode": "thinking_budget", "thinkingBudget": -1},
            {"mode": "standard"},
        ]

    if provider == "anthropic":
        budget = {"max": 16000, "high": 10000, "medium": 4096, "low": 1024}.get(eff, 16000)
        return [
            {"mode": "extended_thinking", "budget_tokens": budget},
            {"mode": "standard"},
        ]

    return [{"mode": "standard"}]


def call_llm_json(
    provider: str,
    model: str,
    user_prompt: str,
    reasoning_effort: str = "max",
) -> dict[str, Any]:
    provider = provider.lower().strip()
    variants = _build_reasoning_variants(provider, model, reasoning_effort)

    if provider == "openai":
        api_key = os.environ.get("OPENAI_API_KEY", "").strip()
        if not api_key:
            raise RuntimeError("Missing OPENAI_API_KEY environment variable.")
        base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        }
        last_err: Exception | None = None
        content = ""
        for v in variants:
            payload: dict[str, Any] = {
                "model": model,
                "response_format": {"type": "json_object"},
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            }
            if v["mode"] == "reasoning":
                payload["reasoning_effort"] = v["reasoning_effort"]
            else:
                payload["temperature"] = 0.0
            try:
                body = _post_json(f"{base_url}/chat/completions", payload, headers)
                content = body["choices"][0]["message"]["content"]
                last_err = None
                break
            except urllib.error.HTTPError as err:
                last_err = err
                if err.code in {400, 422}:
                    # Retry next fallback variant (e.g., model does not support reasoning_effort)
                    continue
                raise
        if last_err is not None:
            # Final attempt without response_format for strict third-party compatible endpoints
            fallback_payload = {
                "model": model,
                "temperature": 0.0,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            }
            body = _post_json(f"{base_url}/chat/completions", fallback_payload, headers)
            content = body["choices"][0]["message"]["content"]

    elif provider == "gemini":
        api_key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not api_key:
            raise RuntimeError("Missing GEMINI_API_KEY environment variable.")
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{urllib.parse.quote(model)}:generateContent?key={urllib.parse.quote(api_key)}"
        headers = {"Content-Type": "application/json"}
        last_err = None
        body = {}
        for v in variants:
            gen_cfg: dict[str, Any] = {
                "temperature": 0.0,
                "responseMimeType": "application/json",
            }
            if v["mode"] == "thinking_level":
                gen_cfg["thinkingConfig"] = {"thinkingLevel": v["thinkingLevel"]}
            elif v["mode"] == "thinking_budget":
                gen_cfg["thinkingConfig"] = {"thinkingBudget": v["thinkingBudget"]}
            payload = {
                "systemInstruction": {"parts": [{"text": SYSTEM_PROMPT}]},
                "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
                "generationConfig": gen_cfg,
            }
            try:
                body = _post_json(url, payload, headers)
                last_err = None
                break
            except urllib.error.HTTPError as err:
                last_err = err
                if err.code in {400, 422}:
                    continue
                raise
        if last_err is not None:
            raise last_err
        parts = body["candidates"][0]["content"]["parts"]
        text_parts = [p["text"] for p in parts if isinstance(p, dict) and "text" in p and not p.get("thought")]
        content = text_parts[-1] if text_parts else parts[-1]["text"]

    elif provider == "anthropic":
        api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
        if not api_key:
            raise RuntimeError("Missing ANTHROPIC_API_KEY environment variable.")
        headers = {
            "Content-Type": "application/json",
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
        }
        last_err = None
        body = {}
        for v in variants:
            payload = {
                "model": model,
                "system": SYSTEM_PROMPT,
                "messages": [{"role": "user", "content": user_prompt}],
            }
            if v["mode"] == "extended_thinking":
                b = int(v["budget_tokens"])
                payload["max_tokens"] = b + 2048
                payload["thinking"] = {"type": "enabled", "budget_tokens": b}
            else:
                payload["max_tokens"] = 1024
                payload["temperature"] = 0.0
            try:
                body = _post_json("https://api.anthropic.com/v1/messages", payload, headers)
                last_err = None
                break
            except urllib.error.HTTPError as err:
                last_err = err
                if err.code in {400, 422}:
                    continue
                raise
        if last_err is not None:
            raise last_err
        blocks = body.get("content") or []
        text_blocks = [b["text"] for b in blocks if isinstance(b, dict) and b.get("type") == "text" and "text" in b]
        content = text_blocks[-1] if text_blocks else blocks[-1]["text"]
    else:
        raise ValueError(f"Unsupported provider '{provider}'. Choose openai, gemini, or anthropic.")

    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", content.strip(), flags=re.S)
    return json.loads(cleaned)


def build_verified_entry(verified_meta: dict[str, Any], verdict: dict[str, Any], today_iso: str) -> dict[str, Any] | None:
    """Combine deterministic arXiv metadata with schema-checked LLM taxonomy codes."""
    scope_group = verdict.get("scope_group")
    axis1 = verdict.get("axis1_substrate")
    axis2 = verdict.get("axis2_coupling")
    axis3 = verdict.get("axis3_consumption")
    domain = verdict.get("domain")
    eval_role = verdict.get("eval_role", "none")

    if scope_group not in {"method_system", "evaluation_study"}:
        return None
    if axis1 not in AXIS1_ENUM or axis2 not in AXIS2_ENUM or domain not in DOMAIN_TO_GROUP:
        return None
    if eval_role not in EVAL_ROLE_ENUM:
        eval_role = "none"

    if scope_group == "evaluation_study":
        axis3_clean = ["Evaluation, Benchmarks & Probes"]
    else:
        if not isinstance(axis3, list):
            return None
        axis3_clean = []
        for item in axis3:
            if item in AXIS3_ENUM and item not in axis3_clean:
                axis3_clean.append(item)
        if not axis3_clean:
            return None

    summary = re.sub(r"\s+", " ", str(verdict.get("summary") or "").replace("|", "/")).strip()
    if len(summary) > 220:
        summary = summary[:217].rsplit(" ", 1)[0].rstrip(" ,;:-") + "..."
    if len(summary) < 15:
        return None

    short_name = re.sub(r"\s+", " ", str(verdict.get("short_name") or "").replace("|", "/")).strip()[:28]
    arxiv_id = strip_arxiv_version(verified_meta["arxiv_id"])

    return {
        "id": f"arxiv:{arxiv_id}",
        "title": verified_meta["title"],
        "short_name": short_name,
        "authors": verified_meta["authors"],
        "year": int(verified_meta["year"]),
        "venue": f"arXiv {verified_meta['year']}",
        "pub_track": "preprint",
        "url": f"https://arxiv.org/abs/{arxiv_id}",
        "arxiv_id": arxiv_id,
        "doi": "",
        "scope_group": scope_group,
        "cited_in_survey": False,
        "bib_key": None,
        "flagship": False,
        "non_text_verified": bool(verdict.get("non_text_verified", False))
        and scope_group == "method_system"
        and axis1 in {"Pixel / Video Rollouts", "3D / Active-View / Physics", "Latent & Visual Features"},
        "axis1_substrate": axis1,
        "axis2_coupling": axis2,
        "axis3_consumption": axis3_clean,
        "domain_group": DOMAIN_TO_GROUP[domain],
        "domain": domain,
        "eval_role": eval_role,
        "summary": summary,
        "added_date": today_iso,
        "review_status": "auto_pending",
    }


def refresh_metadata_counts(data: dict[str, Any], today_iso: str | None = None) -> None:
    papers = data["papers"]
    m = data["metadata"]
    if today_iso:
        m["corpus_cutoff"] = today_iso
    m["total_papers"] = len(papers)
    m["method_systems"] = sum(1 for p in papers if p["scope_group"] == "method_system")
    m["evaluation_studies"] = sum(1 for p in papers if p["scope_group"] == "evaluation_study")
    m["peer_reviewed"] = sum(1 for p in papers if p["pub_track"] == "peer_reviewed")
    m["preprints"] = sum(1 for p in papers if p["pub_track"] == "preprint")
    m["verified_non_text_studies"] = sum(1 for p in papers if p.get("non_text_verified"))
    m["non_text_substrate_total"] = sum(
        1
        for p in papers
        if p["axis1_substrate"]
        in {"Pixel / Video Rollouts", "3D / Active-View / Physics", "Latent & Visual Features"}
    )
    m["cited_in_survey_core"] = sum(1 for p in papers if p.get("cited_in_survey"))
    m["flagship_count"] = sum(1 for p in papers if p.get("flagship"))


def run_dry_run_self_test(papers_path: Path, provider: str, model: str, reasoning_effort: str) -> int:
    data, existing_arxiv, existing_dois, existing_titles = load_existing_index(papers_path)
    print("=== LLM Paper Radar: --dry-run Self-Test ===")
    print(f"Loaded corpus index: {len(data['papers'])} papers ({len(existing_arxiv)} arXiv IDs, {len(existing_dois)} DOIs)")
    print(f"Configured provider: {provider} | model: {model} | reasoning_effort: {reasoning_effort}")
    print(f"System prompt length: {len(SYSTEM_PROMPT)} chars (encodes 2 inclusion criteria + 3-axis enum schema)")

    # Synthetic local test exercising deduplication + deterministic schema assembly
    mock_candidates = [
        {
            "source": "dry_run_fixture",
            "arxiv_id": "2411.06559v2",  # Existing paper (WebDreamer) -> must be deduplicated!
            "title": "Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents",
            "authors": ["Yu Gu", "Kai Zhang"],
            "year": 2024,
            "published": "2024-11-10",
            "abstract": "Duplicate fixture check.",
            "url": "https://arxiv.org/abs/2411.06559",
        },
        {
            "source": "dry_run_fixture",
            "arxiv_id": "2612.99999",  # Novel fixture -> must pass dedup & schema builder
            "title": "DryRunWM: Deterministic Verification Fixture for LLM Agent World Models",
            "authors": ["Test Researcher"],
            "year": 2026,
            "published": "2026-12-03",
            "abstract": "Fixture abstract testing schema binding.",
            "url": "https://arxiv.org/abs/2612.99999",
        },
    ]
    deduped, skipped = deduplicate_candidates(mock_candidates, existing_arxiv, existing_titles)
    assert skipped == 1 and len(deduped) == 1, f"Dedup self-test failed: skipped={skipped}, kept={len(deduped)}"

    mock_verdict = {
        "decision": "accept",
        "confidence": 0.94,
        "rationale": "Meets both criteria: LLM host + predictive state-delta guardrail.",
        "short_name": "DryRunWM",
        "scope_group": "method_system",
        "non_text_verified": False,
        "axis1_substrate": "State Deltas",
        "axis2_coupling": "Decoupled External Engine",
        "axis3_consumption": ["Safety Guardrails & Recovery"],
        "domain": "Web / GUI / OS",
        "eval_role": "none",
        "summary": "Validates deterministic metadata binding and schema-compliant entry construction without modifying repository files.",
    }
    built = build_verified_entry(deduped[0], mock_verdict, dt.date.today().isoformat())
    assert built is not None and built["id"] == "arxiv:2612.99999", "Schema entry builder self-test failed"
    assert built.get("review_status") == "auto_pending", "Expected auto_pending review_status on staged entry"

    # Verify reasoning variant fallback chain for all 3 providers
    for prov, mdl in (("openai", "o3"), ("gemini", "gemini-2.5-flash"), ("gemini", "gemini-3-pro"), ("anthropic", "claude-sonnet-4-5")):
        vs = _build_reasoning_variants(prov, mdl, "max")
        assert len(vs) >= 2 and vs[-1]["mode"] == "standard", f"Bad reasoning fallback chain for {prov}/{mdl}"

    # Verify in-memory README rendering of auto_pending gray entries
    sys.path.insert(0, str(REPO_ROOT / "scripts"))
    import build_readme  # noqa: E402

    sim_data = {"metadata": dict(data["metadata"]), "papers": list(data["papers"]) + [built]}
    refresh_metadata_counts(sim_data, dt.date.today().isoformat())
    surveys = json.loads((REPO_ROOT / "data" / "surveys.json").read_text(encoding="utf-8"))
    rendered = build_readme.generate_all(sim_data, surveys)
    readme_txt = rendered[REPO_ROOT / "README.md"]
    assert "[Auto-Pending]" in readme_txt and "#8b949e" in readme_txt, "Missing muted gray rendering for auto_pending entry"

    print("Deduplication test: PASS (existing WebDreamer arXiv:2411.06559v2 cleanly filtered)")
    print("Deterministic metadata, schema & auto_pending gray-render test: PASS")
    print("Reasoning-effort fallback chain test (openai/gemini/anthropic): PASS")
    print("Dry-run complete: zero external API calls made, data/papers.json untouched.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Daily/Weekly LLM Paper Radar for Awesome-World-Models-for-LLM-Agents.")
    parser.add_argument("--papers", type=Path, default=PAPERS_PATH)
    parser.add_argument("--provider", default=os.environ.get("LLM_PROVIDER", "openai"), choices=["openai", "gemini", "anthropic"])
    parser.add_argument("--model", default=os.environ.get("LLM_MODEL", "gpt-4o-mini"))
    parser.add_argument(
        "--reasoning-effort",
        default=os.environ.get("LLM_REASONING_EFFORT", "max"),
        choices=["max", "high", "medium", "low", "none"],
        help="Thinking/reasoning strength for supported models (auto-falls back cleanly on non-reasoning models).",
    )
    parser.add_argument("--days", type=int, default=14, help="Lookback window in days for arXiv query.")
    parser.add_argument("--max-results", type=int, default=120, help="Maximum arXiv records to fetch per run.")
    parser.add_argument("--min-confidence", type=float, default=0.75, help="Minimum LLM confidence to auto-stage in Draft PR.")
    parser.add_argument("--report-out", type=Path, default=None, help="Optional Markdown audit report path for Draft PR body.")
    parser.add_argument("--fetch-only", action="store_true", help="Fetch and deduplicate live candidates without calling an LLM.")
    parser.add_argument("--dry-run", action="store_true", help="Run offline self-test of prompt, deduplication, and schema binding.")
    args = parser.parse_args()

    if args.dry_run:
        return run_dry_run_self_test(args.papers, args.provider, args.model, args.reasoning_effort)

    data, existing_arxiv, _, existing_titles = load_existing_index(args.papers)
    raw_candidates = fetch_arxiv_candidates(DEFAULT_ARXIV_QUERY, args.max_results, args.days)
    raw_candidates.extend(fetch_hf_daily_candidates())
    candidates, skipped = deduplicate_candidates(raw_candidates, existing_arxiv, existing_titles)
    print(f"Fetched {len(raw_candidates)} raw candidates -> {len(candidates)} novel ({skipped} duplicates skipped).")

    if args.fetch_only or not candidates:
        for c in candidates[:15]:
            print(f"  [{c['source']}] arXiv:{c['arxiv_id']} ({c['published']}) {c['title']}")
        return 0

    accepted_records: list[tuple[dict[str, Any], dict[str, Any]]] = []
    rejected_log: list[tuple[dict[str, Any], str]] = []
    today_iso = dt.date.today().isoformat()

    for c in candidates:
        user_prompt = (
            f"Title: {c['title']}\n"
            f"arXiv ID: {c['arxiv_id']}\n"
            f"Published: {c['published']}\n"
            f"Abstract: {c['abstract']}\n"
        )
        try:
            verdict = call_llm_json(args.provider, args.model, user_prompt, args.reasoning_effort)
        except Exception as exc:
            rejected_log.append((c, f"LLM call/parse error: {exc}"))
            continue

        if verdict.get("decision") != "accept" or float(verdict.get("confidence", 0.0)) < args.min_confidence:
            rejected_log.append((c, f"Rejected (conf={verdict.get('confidence')}): {verdict.get('rationale', '')}"))
            continue

        # Anti-hallucination verification directly against arXiv Atom API
        verified_meta = verify_arxiv_metadata(c["arxiv_id"]) or c
        entry = build_verified_entry(verified_meta, verdict, today_iso)
        if not entry:
            rejected_log.append((c, "Schema constraint check failed on LLM taxonomy output."))
            continue
        accepted_records.append((entry, verdict))

    print(f"Triage complete: {len(accepted_records)} accepted, {len(rejected_log)} rejected.")

    if accepted_records:
        for entry, _ in accepted_records:
            data["papers"].append(entry)
        refresh_metadata_counts(data, today_iso)
        args.papers.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

        subprocess.run([sys.executable, str(REPO_ROOT / "scripts" / "build_readme.py")], check=True)
        subprocess.run([sys.executable, str(REPO_ROOT / "scripts" / "validate_data.py")], check=True)

    if args.report_out:
        lines = [
            f"## Automated LLM Paper Radar Report ({today_iso})",
            "",
            f"- **Provider / Model / Reasoning:** `{args.provider}` / `{args.model}` / `{args.reasoning_effort}`",
            "- **Scope:** Paper list only (`data/papers.json` + Markdown views); newly staged entries are tagged `review_status: auto_pending` (muted gray) pending maintainer full-text check.",
            f"- **Candidates Screened:** {len(candidates)} novel ({skipped} existing corpus duplicates skipped)",
            f"- **Accepted into Draft PR:** {len(accepted_records)}",
            f"- **Rejected / Below Confidence Threshold:** {len(rejected_log)}",
            "",
        ]
        if accepted_records:
            lines.append("### Accepted Candidates (Pending Human Maintainer Sign-Off)")
            lines.append("")
            lines.append("| Paper | Substrate | Coupling | Consumption | Confidence | Rationale |")
            lines.append("| :--- | :--- | :--- | :--- | :---: | :--- |")
            for entry, verdict in accepted_records:
                pws = ", ".join(entry["axis3_consumption"])
                rat = str(verdict.get("rationale", "")).replace("|", "/")
                lines.append(
                    f"| [{entry['title']}]({entry['url']}) | {entry['axis1_substrate']} | "
                    f"{entry['axis2_coupling']} | {pws} | {verdict.get('confidence', 0):.2f} | {rat} |"
                )
            lines.append("")
        args.report_out.write_text("\n".join(lines), encoding="utf-8")

    return 0


if __name__ == "__main__":
    sys.exit(main())
