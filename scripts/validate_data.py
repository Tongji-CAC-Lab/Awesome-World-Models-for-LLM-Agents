#!/usr/bin/env python3
"""CI validation suite for Awesome-World-Models-for-LLM-Agents.

Verifies:
  1. JSON schema compliance of data/papers.json against data/schema.json
     (works with zero external dependencies, and also runs `jsonschema` if installed).
  2. Zero duplicate canonical IDs, arXiv IDs, DOIs, or normalized titles.
  3. Valid URLs and zero broken Markdown table characters / non-English leaks.
  4. Metadata count consistency (total_papers, method_systems, evaluation_studies, etc.).
  5. Every relative file link and internal #anchor link in README.md and docs/ resolves cleanly.
  6. README.md and docs/by_domain.md are strictly in sync with data/papers.json.
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = REPO_ROOT / "data" / "schema.json"
PAPERS_PATH = REPO_ROOT / "data" / "papers.json"
SURVEYS_PATH = REPO_ROOT / "data" / "surveys.json"
TRANSFER_PATH = REPO_ROOT / "data" / "transfer_audit_151.json"
README_PATH = REPO_ROOT / "README.md"
BY_DOMAIN_PATH = REPO_ROOT / "docs" / "by_domain.md"

sys.path.insert(0, str(REPO_ROOT / "scripts"))
import build_readme  # noqa: E402


def norm_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (title or "").lower())


def extract_github_anchors(md_text: str) -> set[str]:
    anchors: set[str] = set()
    counts: Counter[str] = Counter()
    in_code = False
    for line in md_text.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        for am in re.finditer(r'<a\s+id="([^"]+)"', line):
            anchors.add(am.group(1))
        hm = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if hm:
            raw = hm.group(1)
            # Strip markdown links/formatting
            raw = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", raw)
            raw = re.sub(r"[`*_\[\]]", "", raw)
            slug = raw.lower().strip()
            slug = re.sub(r"[^\w\s-]", "", slug)
            slug = re.sub(r"\s+", "-", slug)
            idx = counts[slug]
            counts[slug] += 1
            anchors.add(slug if idx == 0 else f"{slug}-{idx}")
    return anchors


def validate_against_schema(data: dict[str, Any], schema: dict[str, Any]) -> list[str]:
    errors: list[str] = []

    # Optional jsonschema library validation if installed in environment
    try:
        import jsonschema  # type: ignore

        validator = jsonschema.Draft202012Validator(schema)
        for err in sorted(validator.iter_errors(data), key=lambda e: list(e.path)):
            path = ".".join(str(x) for x in err.path) or "<root>"
            errors.append(f"[jsonschema] {path}: {err.message}")
        return errors
    except ImportError:
        pass

    # Built-in zero-dependency strict validator matching data/schema.json
    if not isinstance(data, dict) or set(data.keys()) != {"metadata", "papers"}:
        errors.append("Root JSON must contain exactly keys: 'metadata' and 'papers'.")
        return errors

    paper_def = schema["$defs"]["paper"]
    req_fields = set(paper_def["required"])
    allowed_fields = set(paper_def["properties"].keys())
    props = paper_def["properties"]

    id_re = re.compile(props["id"]["pattern"])
    url_re = re.compile(props["url"]["pattern"])
    date_re = re.compile(props["added_date"]["pattern"])
    sum_re = re.compile(props["summary"]["pattern"])

    enum_fields = {
        "pub_track": set(props["pub_track"]["enum"]),
        "scope_group": set(props["scope_group"]["enum"]),
        "axis1_substrate": set(props["axis1_substrate"]["enum"]),
        "axis2_coupling": set(props["axis2_coupling"]["enum"]),
        "domain_group": set(props["domain_group"]["enum"]),
        "domain": set(props["domain"]["enum"]),
        "eval_role": set(props["eval_role"]["enum"]),
    }
    axis3_enum = set(props["axis3_consumption"]["items"]["enum"])

    papers = data["papers"]
    if not isinstance(papers, list) or len(papers) == 0:
        errors.append("'papers' must be a non-empty list.")
        return errors

    for i, p in enumerate(papers):
        tag = f"papers[{i}] ({p.get('id', '?')})"
        if not isinstance(p, dict):
            errors.append(f"{tag}: entry must be an object.")
            continue
        missing = req_fields - set(p.keys())
        extra = set(p.keys()) - allowed_fields
        if missing:
            errors.append(f"{tag}: missing required fields {sorted(missing)}")
        if extra:
            errors.append(f"{tag}: unexpected fields {sorted(extra)}")
        if not id_re.match(str(p.get("id", ""))):
            errors.append(f"{tag}: invalid canonical id '{p.get('id')}'")
        if not isinstance(p.get("title"), str) or not (4 <= len(p["title"]) <= 320):
            errors.append(f"{tag}: invalid title length")
        if not isinstance(p.get("authors"), list) or len(p["authors"]) == 0:
            errors.append(f"{tag}: authors must be a non-empty list")
        if not isinstance(p.get("year"), int) or not (2018 <= p["year"] <= 2030):
            errors.append(f"{tag}: invalid year '{p.get('year')}'")
        if not url_re.match(str(p.get("url", ""))):
            errors.append(f"{tag}: invalid url '{p.get('url')}'")
        if not date_re.match(str(p.get("added_date", ""))):
            errors.append(f"{tag}: invalid added_date '{p.get('added_date')}'")
        summ = str(p.get("summary", ""))
        if not (15 <= len(summ) <= 240) or not sum_re.match(summ):
            errors.append(f"{tag}: invalid summary length or forbidden chars (len={len(summ)})")
        for ef, allowed in enum_fields.items():
            if p.get(ef) not in allowed:
                errors.append(f"{tag}: invalid {ef}='{p.get(ef)}'")
        if "review_status" in p and p["review_status"] not in {"verified", "auto_pending"}:
            errors.append(f"{tag}: invalid review_status='{p.get('review_status')}'")
        if "published_date" in p and not re.match(r"^\d{4}-\d{2}(-\d{2})?$", str(p["published_date"])):
            errors.append(f"{tag}: invalid published_date='{p.get('published_date')}'")
        a3 = p.get("axis3_consumption")
        if not isinstance(a3, list) or len(a3) == 0 or len(a3) != len(set(a3)):
            errors.append(f"{tag}: axis3_consumption must be a non-empty list of unique strings")
        elif any(x not in axis3_enum for x in a3):
            errors.append(f"{tag}: invalid axis3_consumption values {a3}")

    return errors


def validate_semantics(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    papers = data["papers"]
    meta = data["metadata"]

    seen_ids: set[str] = set()
    seen_arxiv: set[str] = set()
    seen_doi: set[str] = set()
    seen_titles: dict[str, str] = {}

    for p in papers:
        pid = p["id"]
        if pid in seen_ids:
            errors.append(f"Duplicate canonical id: {pid}")
        seen_ids.add(pid)

        arx = (p.get("arxiv_id") or "").strip()
        if arx:
            if arx in seen_arxiv:
                errors.append(f"Duplicate arxiv_id: {arx}")
            seen_arxiv.add(arx)

        doi = (p.get("doi") or "").strip().lower()
        if doi:
            if doi in seen_doi:
                errors.append(f"Duplicate doi: {doi}")
            seen_doi.add(doi)

        nt = norm_title(p["title"])
        if nt in seen_titles:
            errors.append(f"Duplicate normalized title: '{p['title']}' ({pid} vs {seen_titles[nt]})")
        seen_titles[nt] = pid

        parsed = urlparse(p["url"])
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            errors.append(f"Malformed URL for {pid}: {p['url']}")
        if arx and not re.match(r"^\d{4}\.\d{4,5}(v\d+)?$", arx):
            errors.append(f"Invalid arxiv_id format for {pid}: '{arx}'")
        if parsed.netloc == "arxiv.org" and not re.match(r"^/abs/\d{4}\.\d{4,5}(v\d+)?$", parsed.path):
            errors.append(f"Invalid arXiv URL path for {pid}: {p['url']}")

    # Metadata count consistency
    checks = {
        "total_papers": len(papers),
        "method_systems": sum(1 for p in papers if p["scope_group"] == "method_system"),
        "evaluation_studies": sum(1 for p in papers if p["scope_group"] == "evaluation_study"),
        "verified_non_text_studies": sum(1 for p in papers if p.get("non_text_verified")),
        "cited_in_survey_core": sum(1 for p in papers if p.get("cited_in_survey")),
    }
    for k, expected in checks.items():
        if meta.get(k) != expected:
            errors.append(f"metadata.{k}={meta.get(k)} disagrees with actual count {expected}")

    if "non_text_substrate_total" in meta:
        actual_nt = sum(
            1 for p in papers if p["axis1_substrate"] in build_readme.NON_TEXT_SUBSTRATES
        )
        if meta["non_text_substrate_total"] != actual_nt:
            errors.append(
                f"metadata.non_text_substrate_total={meta['non_text_substrate_total']} disagrees with actual count {actual_nt}"
            )

    if checks["method_systems"] + checks["evaluation_studies"] != checks["total_papers"]:
        errors.append("method_systems + evaluation_studies != total_papers")

    return errors


def validate_surveys_and_transfer(
    surveys: dict[str, Any], transfer: dict[str, Any]
) -> list[str]:
    errors: list[str] = []
    req_t1_keys = {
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
    }
    valid_vals = {"full", "partial", "none", "none*", "partial†", "none‡", "full◇"}

    t1_rows = [s for s in surveys.get("surveys", []) if s.get("in_table1")]
    if len(t1_rows) != 10:
        errors.append(f"data/surveys.json: expected 10 Table 1 rows, got {len(t1_rows)}")
    for s in t1_rows:
        t1 = s.get("table1")
        if not isinstance(t1, dict) or set(t1.keys()) != req_t1_keys:
            errors.append(f"data/surveys.json ({s.get('id')}): invalid or incomplete 'table1' keys")
            continue
        for k, v in t1.items():
            if v not in valid_vals:
                errors.append(f"data/surveys.json ({s.get('id')}): invalid table1[{k}]='{v}'")

    configs = transfer.get("configurations", [])
    families = transfer.get("mechanism_families", [])
    if len(configs) != 151 or transfer.get("deduplicated_configurations") != 151:
        errors.append(f"data/transfer_audit_151.json: expected 151 configurations, got {len(configs)}")
    if len(families) != 28 or transfer.get("unique_mechanism_families") != 28:
        errors.append(f"data/transfer_audit_151.json: expected 28 mechanism families, got {len(families)}")

    gc = Counter(c.get("generality_class") for c in configs)
    if gc.get("general") != 85 or gc.get("conditional") != 66:
        errors.append(f"data/transfer_audit_151.json: generality split mismatch {dict(gc)} (expected 85/66)")
    bc = Counter(c.get("backend_binding_status") for c in configs)
    if bc.get("domain_bound") != 3 or bc.get("not_assessed") != 148:
        errors.append(f"data/transfer_audit_151.json: binding split mismatch {dict(bc)} (expected domain_bound=3, not_assessed=148)")

    return errors


def validate_markdown_links(md_path: Path) -> list[str]:
    errors: list[str] = []
    text = md_path.read_text(encoding="utf-8")
    anchors = extract_github_anchors(text)
    in_code = False

    for lineno, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        for m in re.finditer(r"!?\[[^\]]*\]\(([^)]+)\)", line):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if target.startswith("#"):
                anc = target[1:]
                if anc not in anchors:
                    errors.append(f"{md_path.name}:{lineno}: broken internal anchor '#{anc}'")
            else:
                file_part, _, frag = target.partition("#")
                resolved = (md_path.parent / file_part).resolve()
                if not resolved.exists():
                    errors.append(f"{md_path.name}:{lineno}: broken relative link '{target}'")
                elif frag and resolved.suffix.lower() == ".md":
                    target_anchors = extract_github_anchors(resolved.read_text(encoding="utf-8"))
                    if frag not in target_anchors:
                        errors.append(
                            f"{md_path.name}:{lineno}: broken cross-file anchor '{target}'"
                        )
    return errors


def main() -> int:
    all_errors: list[str] = []

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    data = json.loads(PAPERS_PATH.read_text(encoding="utf-8"))
    surveys = json.loads(SURVEYS_PATH.read_text(encoding="utf-8"))
    transfer = json.loads(TRANSFER_PATH.read_text(encoding="utf-8"))

    all_errors.extend(validate_against_schema(data, schema))
    all_errors.extend(validate_semantics(data))
    all_errors.extend(validate_surveys_and_transfer(surveys, transfer))

    # Check all generated Markdown views are strictly in sync
    expected_outputs = build_readme.generate_all(data, surveys, transfer)
    for out_path, expected_text in expected_outputs.items():
        if not out_path.exists() or out_path.read_text(encoding="utf-8") != expected_text:
            rel = out_path.relative_to(REPO_ROOT)
            all_errors.append(
                f"{rel} is out of sync with data/papers.json (run `python -X utf8 scripts/build_readme.py`)."
            )

    # Validate local links & anchors in generated and hand-written markdown docs
    md_files = list(expected_outputs.keys()) + [
        REPO_ROOT / "CONTRIBUTING.md",
        REPO_ROOT / "docs" / "taxonomy.md",
        REPO_ROOT / "docs" / "auto_update_architecture.md",
    ]
    for md_file in md_files:
        if md_file.exists():
            all_errors.extend(validate_markdown_links(md_file))

    if all_errors:
        print(f"VALIDATION FAILED ({len(all_errors)} error(s)):", file=sys.stderr)
        for err in all_errors[:40]:
            print(f"  - {err}", file=sys.stderr)
        return 1

    m = data["metadata"]
    print(
        f"VALIDATION PASSED: {m['total_papers']} papers "
        f"({m['method_systems']} method + {m['evaluation_studies']} eval, "
        f"{m.get('non_text_substrate_total', '?')} non-text substrates / "
        f"{m['verified_non_text_studies']} verified non-text method tag, "
        f"{m.get('trained_world_models', '?')} trained, "
        f"{m['cited_in_survey_core']} cited in survey) | "
        f"10 Table 1 rows | {transfer['deduplicated_configurations']} transfer configs ({transfer['unique_mechanism_families']} families) | "
        f"0 schema errors | 0 duplicates | 0 broken links | {len(expected_outputs)} Markdown views in sync."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
