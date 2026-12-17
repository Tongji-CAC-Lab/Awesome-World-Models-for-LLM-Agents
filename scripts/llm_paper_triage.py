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
import time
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
OPENALEX_API_URL = "https://api.openalex.org/works"
CROSSREF_API_URL = "https://api.crossref.org/works"
POLITE_MAILTO = "yishuoli@tongji.edu.cn"

WM_FILTER_PAT = re.compile(
    r"\b(world[- ]models?|world[- ]modeling|environment simulator|mental simulation|predictive guardrail)\b",
    re.I,
)
AGENT_FILTER_PAT = re.compile(
    r"\b(llm|llms|vlm|vlms|language model|vision-language|agent|agents|agentic)\b",
    re.I,
)
SKIP_DOI_PREFIXES = (
    "10.5281/zenodo.",
    "10.6084/",
    "10.17605/",
    "10.7910/",
)
PREPRINT_DOI_PREFIXES = (
    "10.48550/arxiv.",
    "10.20944/preprints",
    "10.36227/techrxiv",
    "10.2139/ssrn",
    "10.1101/",
    "10.31224/",
    "10.21203/rs.",
    "10.26434/chemrxiv",
)
PREPRINT_VENUE_PAT = re.compile(
    r"\b(arxiv|preprints\.org|preprints|techrxiv|ssrn|biorxiv|medrxiv|engrxiv|research\s*square|chemrxiv|hal)\b",
    re.I,
)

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

SYSTEM_PROMPT = f"""You are a STRICT, PRECISION-FIRST academic screening and coding agent for the ACM Computing Surveys companion repository:
"World Models in LLM-Based Agents: Substrates, Coupling, Consumption, and Evidence".

CORE PRINCIPLE — PRECISION OVER RECALL:
- It is FAR better to reject a borderline paper than to admit a false positive.
- When in doubt, or when the title/abstract is vague about either criterion, ALWAYS output "decision": "reject".
- NEVER infer, assume, or hallucinate an unstated LLM/VLM host, agent control loop, or runtime world-model evaluation loop that is not EXPLICITLY stated in the title/abstract.

Apply BOTH JOINT OPERATIONAL INCLUSION CRITERIA strictly (BOTH must be explicitly satisfied):
1. Substantive LLM/VLM Agent Host (pi_theta): An LLM or VLM explicitly acts as the sequential decision-making / planning / reasoning agent (or VLM-backed world-action policy) CONSUMING world-model predictions to choose actions, verify plans, gate safety, train its policy, or be evaluated as a world-model agent.
   - REJECT classical non-LLM RL / MuJoCo / Atari / diffusion-policy controllers without an explicit LLM or VLM host.
   - REJECT host-less video/3D world generators (e.g., text-to-video, camera-controlled gameplay/street-view generators).
   - REJECT REVERSED-DIRECTION "agentic world builders for humans": playable video/3D worlds where LLM coding agents build scenes, 3D boxes, assets, or NPC scripts for a HUMAN user/player to explore (e.g., JiT-World). The LLM/VLM must be the decision-making consumer of the world model, NOT merely a scene generator for human players.
2. Actionable World Modeling (M_phi): A runtime module or predictive training objective explicitly maintains or predicts latent state (H=0), action-conditioned transitions (H>=1), adaptive actors, or executable environment laws that are actively consumed by the agent for grounding, lookahead/search, safety guardrails, policy training/internalization, or agent-loop evaluation.
   - REJECT static multi-image, video-understanding, frame-ordering, or next-frame generation benchmarks (e.g., Orderbench) that benchmark MLLMs, VLAs, and video models on separate non-interactive tasks (such as sorting shuffled frames or predicting a single frame for CLIP/LPIPS/SSIM) with NO interactive agent loop and NO coupled LLM-host + world-model evaluation.
   - REJECT static RAG / episodic memory / knowledge-graph papers unless augmented with explicit action-conditioned transition models or forecast-driven retrieval.
   - REJECT standard VLA / robot policies unless explicitly trained with predictive dynamics / world-action objectives or paired with an explicit world-model rollout / steering module.
   - REJECT offline environment-factory, synthetic-data, or trajectory-annotation pipelines with no agent world-model consumer loop.
   - REJECT pure opinion pieces, position papers without empirical experiments, systems/serving latency benchmarks without agent control, or surveys/reviews (surveys are tracked separately).

Return ONLY a valid JSON object matching this exact schema (no markdown code fences):
{{
  "decision": "accept" | "reject",
  "confidence": 0.0 to 1.0,
  "host_evidence": "Short exact quote or faithful paraphrase from the abstract proving the LLM/VLM decision host (empty string if rejected or missing).",
  "wm_evidence": "Short exact quote or faithful paraphrase from the abstract proving the actionable world model consumed in an agent loop (empty string if rejected or missing).",
  "rationale": "1-2 concise sentences citing exact evidence from title/abstract against both inclusion criteria.",
  "short_name": "System or benchmark acronym if clearly named (<=28 chars), else empty string",
  "scope_group": "method_system" | "evaluation_study",
  "non_text_verified": false,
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


REJECTED_PATH = REPO_ROOT / "data" / "radar_rejected.json"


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
    if REJECTED_PATH.exists():
        rej = json.loads(REJECTED_PATH.read_text(encoding="utf-8"))
        for aid in rej.get("rejected_arxiv_ids", []):
            if aid:
                arxiv_ids.add(strip_arxiv_version(str(aid)))
        for d in rej.get("rejected_dois", []):
            if d:
                dois.add(str(d).lower().strip())
    return data, arxiv_ids, dois, titles


def http_get_text(url: str, timeout: int = 25, max_retries: int = 3) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": f"Awesome-World-Models-for-LLM-Agents/1.0 (mailto:{POLITE_MAILTO})"
        },
    )
    backoff_seq = (4.0, 10.0, 20.0)
    last_exc: Exception | None = None
    for attempt in range(max_retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            last_exc = exc
            if exc.code in (429, 500, 502, 503, 504) and attempt < max_retries:
                ra = exc.headers.get("Retry-After") if exc.headers else None
                try:
                    wait_s = max(3.0, min(float(ra), 45.0)) if ra else backoff_seq[min(attempt, len(backoff_seq) - 1)]
                except ValueError:
                    wait_s = backoff_seq[min(attempt, len(backoff_seq) - 1)]
                print(
                    f"  [HTTP RETRY] {exc.code} from {urllib.parse.urlparse(url).netloc} — waiting {wait_s:.0f}s (attempt {attempt + 1}/{max_retries})",
                    file=sys.stderr,
                )
                time.sleep(wait_s)
                continue
            raise
        except (urllib.error.URLError, TimeoutError) as exc:
            last_exc = exc
            if attempt < max_retries:
                wait_s = backoff_seq[min(attempt, len(backoff_seq) - 1)]
                print(
                    f"  [HTTP RETRY] network error from {urllib.parse.urlparse(url).netloc} — waiting {wait_s:.0f}s (attempt {attempt + 1}/{max_retries})",
                    file=sys.stderr,
                )
                time.sleep(wait_s)
                continue
            raise
    assert last_exc is not None
    raise last_exc


def clean_doi(raw: str) -> str:
    s = (raw or "").strip()
    s = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", s, flags=re.I)
    return s.lower().strip()


def extract_arxiv_from_doi_or_url(doi: str, url: str = "") -> str:
    m = re.search(r"10\.48550/arxiv\.(\d{4}\.\d{4,5})", doi or "", re.I)
    if m:
        return m.group(1)
    m2 = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", url or "", re.I)
    if m2:
        return m2.group(1)
    return ""


def reconstruct_openalex_abstract(inv_index: Any) -> str:
    if not isinstance(inv_index, dict) or not inv_index:
        return ""
    pos_map: dict[int, str] = {}
    for word, positions in inv_index.items():
        if not isinstance(positions, list):
            continue
        for pos in positions:
            if isinstance(pos, int):
                pos_map[pos] = str(word)
    return re.sub(r"\s+", " ", " ".join(pos_map[i] for i in sorted(pos_map))).strip()


def clean_venue_name(raw: str, year: int, is_preprint: bool) -> str:
    v = re.sub(r"\s+", " ", (raw or "").replace("|", "/")).strip()
    if not v or v.lower() in {"unknown", "arxiv"}:
        return f"Preprint {year}" if is_preprint else f"Published {year}"
    if len(v) > 54:
        v = v[:51].rsplit(" ", 1)[0].rstrip(" ,;:-") + "..."
    return v if str(year) in v else f"{v} {year}"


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
    try:
        xml_text = http_get_text(f"{ARXIV_API_URL}?{params}")
        entries = parse_arxiv_atom(xml_text)
    except Exception as exc:
        print(f"  [WARN] arXiv API fetch failed after retries ({exc}); continuing with other sources.", file=sys.stderr)
        return []
    cutoff = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    return [e for e in entries if not e["published"] or e["published"] >= cutoff]


def fetch_hf_daily_candidates() -> list[dict[str, Any]]:
    try:
        raw = json.loads(http_get_text(HF_DAILY_URL))
    except (urllib.error.URLError, json.JSONDecodeError):
        return []
    out: list[dict[str, Any]] = []
    for row in raw if isinstance(raw, list) else []:
        paper = row.get("paper") or {}
        arxiv_id = strip_arxiv_version(str(paper.get("id") or ""))
        if not re.match(r"^\d{4}\.\d{4,5}$", arxiv_id):
            continue
        title = re.sub(r"\s+", " ", (paper.get("title") or "").strip())
        abstract = re.sub(r"\s+", " ", (paper.get("summary") or "").strip())
        blob = f"{title} {abstract}"
        if WM_FILTER_PAT.search(blob) and AGENT_FILTER_PAT.search(blob):
            out.append(
                {
                    "source": "huggingface_daily",
                    "arxiv_id": arxiv_id,
                    "doi": "",
                    "title": title,
                    "authors": [a.get("name", "") for a in (paper.get("authors") or []) if isinstance(a, dict) and a.get("name")],
                    "year": dt.date.today().year,
                    "published": (paper.get("publishedAt") or "")[:10],
                    "venue": f"arXiv {dt.date.today().year}",
                    "pub_track": "preprint",
                    "abstract": abstract,
                    "url": f"https://arxiv.org/abs/{arxiv_id}",
                }
            )
    return out


def fetch_openalex_candidates(days: int, per_page: int = 100) -> list[dict[str, Any]]:
    """Fetch recent journal/conference/preprint candidates via keyless OpenAlex polite pool."""
    today = dt.date.today()
    since = (today - dt.timedelta(days=days)).isoformat()
    params = urllib.parse.urlencode(
        {
            "filter": (
                f'title_and_abstract.search:"world model",type:article|preprint,'
                f"from_publication_date:{since},to_publication_date:{today.isoformat()},has_abstract:true"
            ),
            "per-page": min(max(per_page, 10), 200),
            "sort": "publication_date:desc",
            "mailto": POLITE_MAILTO,
        }
    )
    try:
        raw = json.loads(http_get_text(f"{OPENALEX_API_URL}?{params}", timeout=30))
    except Exception as exc:
        print(f"WARN: OpenAlex keyless fetch skipped ({exc})", file=sys.stderr)
        return []

    out: list[dict[str, Any]] = []
    for w in raw.get("results") or []:
        doi = clean_doi(w.get("doi") or "")
        if doi and doi.startswith(SKIP_DOI_PREFIXES):
            continue
        pl = w.get("primary_location") or {}
        landing = str(pl.get("landing_page_url") or "")
        arxiv_id = extract_arxiv_from_doi_or_url(doi, landing)
        if not arxiv_id and not doi:
            continue
        title = re.sub(r"\s+", " ", (w.get("title") or "").strip())
        abstract = reconstruct_openalex_abstract(w.get("abstract_inverted_index"))
        if not title or len(abstract) < 40:
            continue
        blob = f"{title} {abstract}"
        if not (WM_FILTER_PAT.search(blob) and AGENT_FILTER_PAT.search(blob)):
            continue

        src_obj = pl.get("source") or {}
        src_name = str(src_obj.get("display_name") or "").strip()
        wtype = str(w.get("type") or "").lower()
        is_preprint = (
            wtype == "preprint"
            or bool(arxiv_id and (not src_name or src_name.lower() == "arxiv"))
            or any(doi.startswith(p) for p in PREPRINT_DOI_PREFIXES)
            or bool(PREPRINT_VENUE_PAT.search(src_name))
        )
        pub_date = str(w.get("publication_date") or "")[:10]
        year = int(w.get("publication_year") or (pub_date[:4] if pub_date[:4].isdigit() else today.year))
        authors = [
            ((a.get("author") or {}).get("display_name") or "").strip()
            for a in (w.get("authorships") or [])
            if isinstance(a, dict)
        ]
        authors = [a for a in authors if a] or ["Unknown Author"]
        out.append(
            {
                "source": "openalex",
                "arxiv_id": arxiv_id,
                "doi": "" if (arxiv_id and doi.startswith("10.48550/arxiv.")) else doi,
                "title": title,
                "authors": authors,
                "year": year,
                "published": pub_date,
                "venue": f"arXiv {year}" if (arxiv_id and is_preprint) else clean_venue_name(src_name, year, is_preprint),
                "pub_track": "preprint" if is_preprint else "peer_reviewed",
                "abstract": abstract,
                "url": f"https://arxiv.org/abs/{arxiv_id}" if arxiv_id else f"https://doi.org/{doi}",
            }
        )
    return out


def fetch_crossref_candidates(days: int, rows: int = 50) -> list[dict[str, Any]]:
    """Fetch recent DOI-registered journal/proceedings/preprint works via keyless Crossref polite pool."""
    today = dt.date.today()
    since = (today - dt.timedelta(days=days)).isoformat()
    params = urllib.parse.urlencode(
        {
            "query.title": "world model",
            "filter": f"from-created-date:{since},has-abstract:true",
            "rows": min(max(rows, 10), 100),
            "sort": "relevance",
            "mailto": POLITE_MAILTO,
        }
    )
    try:
        raw = json.loads(http_get_text(f"{CROSSREF_API_URL}?{params}", timeout=30))
    except Exception as exc:
        print(f"WARN: Crossref keyless fetch skipped ({exc})", file=sys.stderr)
        return []

    out: list[dict[str, Any]] = []
    for it in (raw.get("message") or {}).get("items") or []:
        doi = clean_doi(it.get("DOI") or "")
        if not doi or doi.startswith(SKIP_DOI_PREFIXES):
            continue
        arxiv_id = extract_arxiv_from_doi_or_url(doi)
        raw_titles = it.get("title") or []
        title = re.sub(r"\s+", " ", str(raw_titles[0] if raw_titles else "")).strip()
        abstract = re.sub(r"<[^>]+>", " ", str(it.get("abstract") or ""))
        abstract = re.sub(r"\s+", " ", abstract).strip()
        if not title or len(abstract) < 40:
            continue
        blob = f"{title} {abstract}"
        if not (WM_FILTER_PAT.search(blob) and AGENT_FILTER_PAT.search(blob)):
            continue

        ctype = str(it.get("type") or "").lower()
        if ctype in {"dataset", "component", "peer-review", "reference-entry"}:
            continue
        containers = it.get("container-title") or []
        insts = it.get("institution") or []
        venue_raw = str(containers[0] if containers else (insts[0].get("name", "") if insts and isinstance(insts[0], dict) else "")).strip()
        is_preprint = (
            ctype == "posted-content"
            or any(doi.startswith(p) for p in PREPRINT_DOI_PREFIXES)
            or bool(PREPRINT_VENUE_PAT.search(venue_raw))
        )
        created_dt = str(((it.get("created") or {}).get("date-time")) or "")[:10]
        date_parts = ((it.get("issued") or {}).get("date-parts") or [[]])[0]
        year = int(date_parts[0]) if date_parts and isinstance(date_parts[0], int) else today.year
        authors = []
        for a in it.get("author") or []:
            if not isinstance(a, dict):
                continue
            full = f"{(a.get('given') or '').strip()} {(a.get('family') or '').strip()}".strip() or (a.get("name") or "").strip()
            if full:
                authors.append(full)
        authors = authors or ["Unknown Author"]
        out.append(
            {
                "source": "crossref",
                "arxiv_id": arxiv_id,
                "doi": "" if (arxiv_id and doi.startswith("10.48550/arxiv.")) else doi,
                "title": title,
                "authors": authors,
                "year": year,
                "published": created_dt,
                "venue": f"arXiv {year}" if (arxiv_id and is_preprint) else clean_venue_name(venue_raw, year, is_preprint),
                "pub_track": "preprint" if is_preprint else "peer_reviewed",
                "abstract": abstract,
                "url": f"https://arxiv.org/abs/{arxiv_id}" if arxiv_id else f"https://doi.org/{doi}",
            }
        )
    return out


def verify_arxiv_metadata(arxiv_id: str) -> dict[str, Any] | None:
    """Deterministically verify canonical title, authors, year, and URL against arXiv Atom API."""
    clean_id = strip_arxiv_version(arxiv_id)
    if not re.match(r"^\d{4}\.\d{4,5}$", clean_id):
        return None
    try:
        xml_text = http_get_text(f"{ARXIV_API_URL}?id_list={urllib.parse.quote(clean_id)}")
        parsed = parse_arxiv_atom(xml_text)
    except Exception as exc:
        print(f"  [WARN] arXiv metadata re-verify skipped for {clean_id} ({exc}); using fetched API metadata.", file=sys.stderr)
        return None
    for item in parsed:
        if item["arxiv_id"] == clean_id:
            return item
    return None


def deduplicate_candidates(
    candidates: list[dict[str, Any]],
    existing_arxiv: set[str],
    existing_titles: set[str],
    existing_dois: set[str] | None = None,
) -> tuple[list[dict[str, Any]], int]:
    unique: list[dict[str, Any]] = []
    seen_arx = set(existing_arxiv)
    seen_dois = set(existing_dois or set())
    seen_titles = set(existing_titles)
    skipped = 0
    for c in candidates:
        arx = strip_arxiv_version(c.get("arxiv_id", ""))
        doi = clean_doi(c.get("doi", ""))
        nt = norm_title(c.get("title", ""))
        if (arx and arx in seen_arx) or (doi and doi in seen_dois) or (nt and nt in seen_titles):
            skipped += 1
            continue
        if arx:
            seen_arx.add(arx)
        if doi:
            seen_dois.add(doi)
        if nt:
            seen_titles.add(nt)
        unique.append(c)
    return unique, skipped


def _post_json(
    url: str,
    payload: dict[str, Any],
    headers: dict[str, str],
    timeout: int = 180,
    max_retries: int = 4,
) -> dict[str, Any]:
    backoffs = (15, 30, 60, 90)
    data_bytes = json.dumps(payload).encode("utf-8")
    for attempt in range(max_retries + 1):
        req = urllib.request.Request(url, data=data_bytes, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            if err.code in {429, 500, 502, 503, 504} and attempt < max_retries:
                ra = (err.headers or {}).get("Retry-After") if hasattr(err, "headers") else None
                wait_s = backoffs[min(attempt, len(backoffs) - 1)]
                if ra and str(ra).strip().isdigit():
                    wait_s = max(5, min(int(str(ra).strip()), 120))
                print(
                    f"    [RETRY {attempt + 1}/{max_retries}] HTTP {err.code} rate/server limit — sleeping {wait_s}s...",
                    file=sys.stderr,
                )
                time.sleep(wait_s)
                continue
            raise
    raise RuntimeError("Unreachable retry loop termination")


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


def _http_err_detail(err: urllib.error.HTTPError) -> str:
    try:
        raw = err.read().decode("utf-8", errors="replace")
    except Exception:
        raw = ""
    raw = re.sub(r"\s+", " ", raw).strip()
    return f"HTTP {err.code} {err.reason}" + (f": {raw[:220]}" if raw else "")


def call_llm_json(
    provider: str,
    model: str,
    user_prompt: str,
    reasoning_effort: str = "max",
) -> tuple[dict[str, Any], str]:
    provider = provider.lower().strip()
    variants = _build_reasoning_variants(provider, model, reasoning_effort)
    used_mode = "standard"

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
        last_detail = ""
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
                cand_mode = f"reasoning_effort={v['reasoning_effort']}"
            else:
                payload["temperature"] = 0.0
                cand_mode = "standard"
            try:
                body = _post_json(f"{base_url}/chat/completions", payload, headers)
                content = body["choices"][0]["message"]["content"]
                used_mode = cand_mode
                last_err = None
                break
            except urllib.error.HTTPError as err:
                last_err = err
                last_detail = _http_err_detail(err)
                if err.code in {400, 422}:
                    continue
                raise RuntimeError(last_detail) from err
        if last_err is not None:
            fallback_payload = {
                "model": model,
                "temperature": 0.0,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            }
            try:
                body = _post_json(f"{base_url}/chat/completions", fallback_payload, headers)
                content = body["choices"][0]["message"]["content"]
                used_mode = "standard(no_json_mode)"
            except urllib.error.HTTPError as err:
                raise RuntimeError(_http_err_detail(err)) from err

    elif provider == "gemini":
        api_key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not api_key:
            raise RuntimeError("Missing GEMINI_API_KEY environment variable.")
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{urllib.parse.quote(model)}:generateContent?key={urllib.parse.quote(api_key)}"
        headers = {"Content-Type": "application/json"}
        last_err = None
        last_detail = ""
        body = {}
        for v in variants:
            gen_cfg: dict[str, Any] = {
                "temperature": 0.0,
                "responseMimeType": "application/json",
            }
            if v["mode"] == "thinking_level":
                gen_cfg["thinkingConfig"] = {"thinkingLevel": v["thinkingLevel"]}
                cand_mode = f"thinkingLevel={v['thinkingLevel']}"
            elif v["mode"] == "thinking_budget":
                gen_cfg["thinkingConfig"] = {"thinkingBudget": v["thinkingBudget"]}
                cand_mode = f"thinkingBudget={v['thinkingBudget']}"
            else:
                cand_mode = "standard"
            payload = {
                "systemInstruction": {"parts": [{"text": SYSTEM_PROMPT}]},
                "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
                "generationConfig": gen_cfg,
            }
            try:
                body = _post_json(url, payload, headers)
                used_mode = cand_mode
                last_err = None
                break
            except urllib.error.HTTPError as err:
                last_err = err
                last_detail = _http_err_detail(err)
                if err.code in {400, 422}:
                    continue
                raise RuntimeError(last_detail) from err
        if last_err is not None:
            raise RuntimeError(last_detail or str(last_err)) from last_err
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
        last_detail = ""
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
                cand_mode = f"extended_thinking={b}"
            else:
                payload["max_tokens"] = 1024
                payload["temperature"] = 0.0
                cand_mode = "standard"
            try:
                body = _post_json("https://api.anthropic.com/v1/messages", payload, headers)
                used_mode = cand_mode
                last_err = None
                break
            except urllib.error.HTTPError as err:
                last_err = err
                last_detail = _http_err_detail(err)
                if err.code in {400, 422}:
                    continue
                raise RuntimeError(last_detail) from err
        if last_err is not None:
            raise RuntimeError(last_detail or str(last_err)) from last_err
        blocks = body.get("content") or []
        text_blocks = [b["text"] for b in blocks if isinstance(b, dict) and b.get("type") == "text" and "text" in b]
        content = text_blocks[-1] if text_blocks else blocks[-1]["text"]
    else:
        raise ValueError(f"Unsupported provider '{provider}'. Choose openai, gemini, or anthropic.")

    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", content.strip(), flags=re.S)
    return json.loads(cleaned), used_mode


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
    arxiv_id = strip_arxiv_version(verified_meta.get("arxiv_id") or "")
    doi = clean_doi(verified_meta.get("doi") or "")
    year = int(verified_meta["year"])

    if arxiv_id:
        canonical_id = f"arxiv:{arxiv_id}"
        canonical_url = f"https://arxiv.org/abs/{arxiv_id}"
        pub_track = verified_meta.get("pub_track") or "preprint"
        venue = verified_meta.get("venue") or f"arXiv {year}"
    elif doi and doi.startswith("10."):
        canonical_id = f"doi:{doi}"
        canonical_url = f"https://doi.org/{doi}"
        pub_track = verified_meta.get("pub_track") or "peer_reviewed"
        venue = verified_meta.get("venue") or (f"Preprint {year}" if pub_track == "preprint" else f"Published {year}")
    else:
        return None

    if pub_track not in {"peer_reviewed", "preprint"}:
        pub_track = "preprint"

    entry: dict[str, Any] = {
        "id": canonical_id,
        "title": verified_meta["title"],
        "short_name": short_name,
        "authors": verified_meta["authors"],
        "year": year,
        "venue": venue[:120],
        "pub_track": pub_track,
        "url": canonical_url,
        "arxiv_id": arxiv_id,
        "doi": doi,
        "scope_group": scope_group,
        "cited_in_survey": False,
        "bib_key": None,
        "flagship": False,
        "non_text_verified": False,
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
    pub_raw = str(verified_meta.get("published") or "").strip()[:10]
    if re.match(r"^\d{4}-\d{2}(-\d{2})?$", pub_raw):
        entry["published_date"] = pub_raw
    return entry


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
            "arxiv_id": "2612.99999",  # Novel arXiv fixture -> must pass dedup & schema builder
            "doi": "",
            "title": "DryRunWM: Deterministic Verification Fixture for LLM Agent World Models",
            "authors": ["Test Researcher"],
            "year": 2026,
            "published": "2026-12-03",
            "abstract": "Fixture abstract testing schema binding.",
            "url": "https://arxiv.org/abs/2612.99999",
        },
        {
            "source": "openalex",
            "arxiv_id": "",
            "doi": "10.1145/9999999.9999999",  # Novel DOI-only peer-reviewed fixture
            "title": "DryRunDOI: Peer-Reviewed Non-arXiv World Model Fixture for Agent Control",
            "authors": ["Jane Doe"],
            "year": 2026,
            "published": "2026-12-10",
            "venue": "ACM Test Conf 2026",
            "pub_track": "peer_reviewed",
            "abstract": "Fixture testing keyless OpenAlex/Crossref DOI-only peer-reviewed ingestion.",
            "url": "https://doi.org/10.1145/9999999.9999999",
        },
    ]
    mock_candidates.append(
        {
            "source": "dry_run_fixture",
            "arxiv_id": "2612.24283",  # Maintainer-rejected Orderbench -> must be filtered by radar_rejected.json!
            "doi": "",
            "title": "Orderbench: Static Multi-Image Benchmark Fixture",
            "authors": ["Test Author"],
            "year": 2026,
            "published": "2026-12-16",
            "abstract": "Blocklist dedup check.",
            "url": "https://arxiv.org/abs/2612.24283",
        }
    )
    deduped, skipped = deduplicate_candidates(mock_candidates, existing_arxiv, existing_titles, existing_dois)
    assert skipped == 2 and len(deduped) == 2, f"Dedup self-test failed: skipped={skipped}, kept={len(deduped)}"

    mock_verdict = {
        "decision": "accept",
        "confidence": 0.94,
        "host_evidence": "LLM agent selects web actions across multi-step browser episodes.",
        "wm_evidence": "Learned state-delta guardrail forecasts irreversible transitions before execution.",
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
    built_doi = build_verified_entry(deduped[1], {**mock_verdict, "short_name": "DryRunDOI"}, dt.date.today().isoformat())
    assert built is not None and built["id"] == "arxiv:2612.99999", "Schema entry builder self-test failed"
    assert built_doi is not None and built_doi["id"] == "doi:10.1145/9999999.9999999" and built_doi["pub_track"] == "peer_reviewed", "DOI builder self-test failed"
    assert built.get("review_status") == "auto_pending" and built_doi.get("review_status") == "auto_pending", "Expected auto_pending review_status"

    # Verify reasoning variant fallback chain for all 3 providers
    for prov, mdl in (("openai", "o3"), ("gemini", "gemini-2.5-flash"), ("gemini", "gemini-3-pro"), ("anthropic", "claude-sonnet-4-5")):
        vs = _build_reasoning_variants(prov, mdl, "max")
        assert len(vs) >= 2 and vs[-1]["mode"] == "standard", f"Bad reasoning fallback chain for {prov}/{mdl}"

    # Verify in-memory README rendering of auto_pending gray entries (both arXiv & DOI)
    sys.path.insert(0, str(REPO_ROOT / "scripts"))
    import build_readme  # noqa: E402

    sim_data = {"metadata": dict(data["metadata"]), "papers": list(data["papers"]) + [built, built_doi]}
    refresh_metadata_counts(sim_data, dt.date.today().isoformat())
    surveys = json.loads((REPO_ROOT / "data" / "surveys.json").read_text(encoding="utf-8"))
    rendered = build_readme.generate_all(sim_data, surveys)
    readme_txt = rendered[REPO_ROOT / "README.md"]
    assert "[Auto-Pending]" in readme_txt and "#656d76" in readme_txt and "DryRunDOI" in readme_txt, "Missing muted gray rendering for auto_pending entry"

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
    parser.add_argument("--days", type=int, default=3, help="Lookback window in days for arXiv/OpenAlex/Crossref queries.")
    parser.add_argument("--max-results", type=int, default=60, help="Maximum arXiv records to fetch per run.")
    parser.add_argument("--min-confidence", type=float, default=0.85, help="Minimum LLM confidence to auto-sync (precision-first default: 0.85).")
    parser.add_argument(
        "--request-interval",
        type=float,
        default=float(os.environ.get("LLM_REQUEST_INTERVAL", "0")),
        help="Optional seconds to pause between consecutive LLM API calls (default 0).",
    )
    parser.add_argument("--report-out", type=Path, default=None, help="Optional Markdown audit report path for Draft PR body.")
    parser.add_argument("--fetch-only", action="store_true", help="Fetch and deduplicate live candidates without calling an LLM.")
    parser.add_argument("--dry-run", action="store_true", help="Run offline self-test of prompt, deduplication, and schema binding.")
    args = parser.parse_args()

    if args.dry_run:
        return run_dry_run_self_test(args.papers, args.provider, args.model, args.reasoning_effort)

    data, existing_arxiv, existing_dois, existing_titles = load_existing_index(args.papers)
    raw_candidates = fetch_arxiv_candidates(DEFAULT_ARXIV_QUERY, args.max_results, args.days)
    raw_candidates.extend(fetch_hf_daily_candidates())
    raw_candidates.extend(fetch_openalex_candidates(args.days))
    raw_candidates.extend(fetch_crossref_candidates(args.days))
    candidates, skipped = deduplicate_candidates(raw_candidates, existing_arxiv, existing_titles, existing_dois)
    print(f"Fetched {len(raw_candidates)} raw candidates (arXiv+HF+OpenAlex+Crossref) -> {len(candidates)} novel ({skipped} duplicates skipped).")

    if args.fetch_only or not candidates:
        for c in candidates[:25]:
            cid = f"arXiv:{c['arxiv_id']}" if c.get("arxiv_id") else f"DOI:{c.get('doi','')}"
            print(f"  [{c['source']}] {cid} ({c['published']}) {c['title']}")
        return 0

    accepted_records: list[tuple[dict[str, Any], dict[str, Any]]] = []
    rejected_log: list[tuple[dict[str, Any], str]] = []
    error_log: list[tuple[dict[str, Any], str]] = []
    active_modes: set[str] = set()
    today_iso = dt.date.today().isoformat()

    print(f"Screening {len(candidates)} novel candidates with provider={args.provider}, model={args.model}, reasoning={args.reasoning_effort}, interval={args.request_interval}s...")
    for idx_c, c in enumerate(candidates):
        if idx_c > 0 and args.request_interval > 0:
            time.sleep(args.request_interval)
        cid = f"arXiv:{c['arxiv_id']}" if c.get("arxiv_id") else f"DOI:{c.get('doi', '')}"
        cid_line = f"arXiv ID: {c['arxiv_id']}" if c.get("arxiv_id") else f"DOI: {c.get('doi', '')} | Venue: {c.get('venue', '')}"
        user_prompt = (
            f"Title: {c['title']}\n"
            f"{cid_line}\n"
            f"Published: {c['published']}\n"
            f"Abstract: {c['abstract']}\n"
        )
        try:
            verdict, used_mode = call_llm_json(args.provider, args.model, user_prompt, args.reasoning_effort)
            active_modes.add(used_mode)
        except Exception as exc:
            msg = f"LLM call/parse error: {exc}"
            error_log.append((c, msg))
            print(f"  [ERROR]  {cid} ({c['source']}) — {msg}", file=sys.stderr)
            continue

        conf = float(verdict.get("confidence", 0.0))
        rat = re.sub(r"\s+", " ", str(verdict.get("rationale", ""))).strip()
        host_ev = re.sub(r"\s+", " ", str(verdict.get("host_evidence", ""))).strip()
        wm_ev = re.sub(r"\s+", " ", str(verdict.get("wm_evidence", ""))).strip()
        if verdict.get("decision") != "accept" or conf < args.min_confidence:
            msg = f"Rejected (conf={conf:.2f}, {used_mode}): {rat}"
            rejected_log.append((c, msg))
            print(f"  [REJECT {conf:.2f} | {used_mode}] {cid} — {c['title'][:75]} | {rat[:140]}")
            continue
        if len(host_ev) < 12 or len(wm_ev) < 12:
            msg = f"Rejected (missing explicit host/WM evidence, conf={conf:.2f}, {used_mode}): {rat}"
            rejected_log.append((c, msg))
            print(f"  [REJECT-UNGND {conf:.2f} | {used_mode}] {cid} — {c['title'][:75]} | Missing concrete host/WM evidence")
            continue

        # Anti-hallucination deterministic metadata verification:
        # Candidates fetched from source=="arxiv" already carry canonical arXiv Atom XML metadata;
        # only call arXiv id_list for non-arXiv sources (HF Daily / OpenAlex / Crossref) that expose an arXiv ID.
        if c.get("arxiv_id") and c.get("source") != "arxiv":
            verified_meta = verify_arxiv_metadata(c["arxiv_id"]) or c
        else:
            verified_meta = c
        if c.get("arxiv_id") and verified_meta is not c:
            verified_meta.setdefault("doi", c.get("doi", ""))
            verified_meta.setdefault("venue", c.get("venue", f"arXiv {verified_meta['year']}"))
            verified_meta.setdefault("pub_track", c.get("pub_track", "preprint"))
        entry = build_verified_entry(verified_meta, verdict, today_iso)
        if not entry:
            msg = f"Schema constraint check failed on LLM taxonomy output ({used_mode})."
            error_log.append((c, msg))
            print(f"  [SCHEMA_ERR] {cid} — {msg}", file=sys.stderr)
            continue
        accepted_records.append((entry, verdict))
        print(f"  [ACCEPT {conf:.2f} | {used_mode}] {cid} — {entry['title'][:75]} ({entry['axis1_substrate']} / {entry['domain']})")

    modes_str = ", ".join(sorted(active_modes)) if active_modes else "none (all failed)"
    print(
        f"Triage complete: {len(accepted_records)} accepted, {len(rejected_log)} rejected, "
        f"{len(error_log)} API/schema errors | active_mode={modes_str}."
    )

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
            f"- **Provider / Model / Reasoning:** `{args.provider}` / `{args.model}` / requested=`{args.reasoning_effort}`, active=`{modes_str}`",
            "- **Scope:** Paper list only (`data/papers.json` + Markdown views); newly staged entries are tagged `review_status: auto_pending` (muted gray) pending maintainer full-text check.",
            f"- **Candidates Screened:** {len(candidates)} novel ({skipped} existing corpus duplicates skipped)",
            f"- **Auto-Synced to `main` (`auto_pending`):** {len(accepted_records)}",
            f"- **Rejected / Below Confidence Threshold:** {len(rejected_log)}",
            f"- **API / Parse / Schema Errors:** {len(error_log)}",
            "",
        ]
        if accepted_records:
            lines.append("### Auto-Synced Candidates (Muted Gray — Pending Maintainer Full-Text Check)")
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
        if error_log:
            lines.append("### API / Schema Errors")
            lines.append("")
            lines.append("| Candidate | Source | Error |")
            lines.append("| :--- | :--- | :--- |")
            for c, msg in error_log[:30]:
                t_esc = c["title"].replace("|", "/")[:90]
                m_esc = msg.replace("|", "/")[:200]
                lines.append(f"| [{t_esc}]({c['url']}) | {c['source']} | {m_esc} |")
            lines.append("")
        if rejected_log:
            lines.append("<details>")
            lines.append(f"<summary><strong>Rejected Candidates ({len(rejected_log)})</strong></summary>")
            lines.append("")
            lines.append("| Candidate | Source | Decision & Rationale |")
            lines.append("| :--- | :--- | :--- |")
            for c, msg in rejected_log[:60]:
                t_esc = c["title"].replace("|", "/")[:90]
                m_esc = msg.replace("|", "/")[:220]
                lines.append(f"| [{t_esc}]({c['url']}) | {c['source']} | {m_esc} |")
            lines.append("")
            lines.append("</details>")
            lines.append("")
        args.report_out.write_text("\n".join(lines), encoding="utf-8")

    if candidates and len(error_log) == len(candidates):
        print("FATAL: Every LLM screening call failed — failing workflow so API configuration errors are not hidden.", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
