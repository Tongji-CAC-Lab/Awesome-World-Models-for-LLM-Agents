# Automated Paper Radar Architecture: LLM Triage Agent → Validated Auto-Sync to `main`

This document explains why naive keyword scrapers break down on *"world model"* literature and details the production architecture implemented in [`scripts/llm_paper_triage.py`](../scripts/llm_paper_triage.py) and [`.github/workflows/paper-radar-daily.yml`](../.github/workflows/paper-radar-daily.yml).

---

## 1. Why Pure Keyword Scrapers Fail

In our screening protocol (adapted from PRISMA 2020), broad bibliographic queries for `"world model" + "LLM / agent"` returned **18,765 initial records** through the manuscript cutoff (`2026-12-09`, yielding **441** full-text verified empirical studies — expanded to **460** through `2026-12-16` after full-text screening 39 additional candidates). Pure keyword rules fail along four systematic axes:

| False-Positive Category | Why Keyword Matching Triggers | Why Our Survey Excludes It |
| :--- | :--- | :--- |
| **Host-Less Video / 3D World Generators** | Titles prominently mention *"World Model"*, *"Multimodal"*, and *"Interactive"* | No substantive LLM/VLM decision-making host (`pi_theta`) consumes the generated rollout |
| **Classical Non-LLM MBRL / VLA Policies** | Abstracts mention *"world model"*, *"planning"*, and *"agent"* | Controllers are Dreamer/TD-MPC/diffusion-policy networks without an LLM/VLM host, or standard VLAs without predictive objectives |
| **Static RAG & Episodic Memory** | Papers call retrieved knowledge graphs *"world knowledge"* or *"agent memory"* | No actionable latent-state filtering (`H=0`) or action-conditioned transition operator (`M_phi`) |
| **Offline Environment Factories & Opinion Drafts** | Papers discuss *"world models for agents"* conceptually or generate static benchmarks offline | Lacks an empirical agent consumption loop or experimental validation |

Conversely, strict narrow keywords miss valid studies that never put `"world model"` in the title (e.g., active 3D viewpoint exploration or predictive runtime guardrails). High recall requires **broad API retrieval** paired with **semantic criteria-grounded LLM triage**.

---

## 2. Pipeline Architecture

```text
  [arXiv Atom API]  [HF Daily]  [OpenAlex (keyless)]  [Crossref (keyless)]
  (cs.AI/CL/CV/RO/LG)  (feed)     (journals/preprints)  (DOI/proceedings)
           \             |                 |                 /
            \------------+-----------------+----------------/
                                  v
     1. Deterministic Deduplication
        (canonical arXiv ID w/o version, normalized DOI, normalized title vs data/papers.json)
                    |
                    v
     2. Criteria-Grounded LLM Triage (temperature = 0.0, strict JSON output)
        - Evaluates Criterion 1 (LLM/VLM host) + Criterion 2 (Actionable WM)
        - Codes Axis I, Axis II, Axis III (multi-label), Domain, Eval Role, Summary
        - Outputs decision + confidence (0-1) + concise rationale
                    |
                    v
     3. Anti-Hallucination Deterministic Verification
        - Re-fetches canonical title, authors, year, URL from arXiv Atom API
        - NEVER trusts LLM-reproduced bibliographic metadata
        - Validates all enum fields & summary rules against data/schema.json
                    |
                    v
     4. Deterministic Regeneration & CI Validation
        - Updates data/papers.json + refreshes metadata counts
        - Runs scripts/build_readme.py (updates README.md & docs/by_domain.md)
        - Runs scripts/validate_data.py (0 schema/dup/link/sync errors)
                    |
                    v
     5. Validated Auto-Sync to main (Paper List Only)
        - Runs scripts/validate_data.py strictly before commit (0 errors gate)
        - Commits ONLY data/papers.json, README.md, and docs/by_*.md to main
        - Auto-added entries are tagged auto_pending (muted gray, pinned at top)
        - Full audit table published to GitHub Actions Job Summary
```

---

## 3. Prompt & Schema Engineering Safeguards

1. **Precision-First Inclusion + Hard-Negative Anchoring:** The system prompt in `scripts/llm_paper_triage.py` prioritizes precision over recall ("when in doubt, reject"), forbids inferring unstated loops, and explicitly blocks six false-positive classes (host-less video generators, reversed-direction human-played world builders such as *JiT-World*, static multi-family VQA/next-frame benchmarks such as *Orderbench*, non-LLM MBRL, static RAG/memory, and offline factories/surveys).
2. **Mandatory Verbatim Evidence Gate + Confidence Gating:** Every `"accept"` decision must populate concrete `host_evidence` and `wm_evidence` quotes grounded in the abstract and clear `--min-confidence` (default **`0.85`**); manually rejected false positives are persisted in [`data/radar_rejected.json`](../data/radar_rejected.json) so they never re-enter future runs.
3. **Closed-Vocabulary Enum Enforcement:** Every taxonomy field (`axis1_substrate`, `axis2_coupling`, `axis3_consumption`, `domain`, `eval_role`, `scope_group`) is constrained to the exact string enums declared in [`data/schema.json`](../data/schema.json). Any out-of-vocabulary LLM output is automatically discarded before touching `data/papers.json`.
4. **Bibliographic Grounding (Zero Hallucinated Citations):** Title, author array, publication year, and canonical URL are always populated deterministically from official arXiv / OpenAlex / Crossref API responses—never copied from LLM completions.

---

## 4. Provider Flexibility & Operating Cost

`scripts/llm_paper_triage.py` uses **zero third-party pip packages** (standard library `urllib` + `xml.etree.ElementTree`) and supports three API backends via environment variables:

| Provider | `LLM_PROVIDER` | Required Secret | Default Model | Typical Weekly Cost (~30–50 novel abstracts) |
| :--- | :---: | :--- | :--- | :---: |
| **OpenAI-Compatible** | `openai` | `OPENAI_API_KEY` (+ optional `OPENAI_BASE_URL`) | `gpt-4o-mini` | ~\$0.01 – \$0.03 / week |
| **Google Gemini** | `gemini` | `GEMINI_API_KEY` | `gemini-2.5-flash` | ~\$0.01 – \$0.02 / week |
| **Anthropic Claude** | `anthropic` | `ANTHROPIC_API_KEY` | `claude-3-5-haiku-latest` | ~\$0.03 – \$0.06 / week |

*(Each paper screening call consumes ~900 input tokens and ~220 output tokens at `temperature=0.0`, making automated weekly screening effectively negligible in cost while keeping human maintainers strictly in control via Draft PR review.)*

---

## 5. Governance: Validated Auto-Sync & Top-Pinned Pending-Review Gray Styling

In [`.github/workflows/paper-radar-daily.yml`](../.github/workflows/paper-radar-daily.yml):
- The workflow runs **daily at 09:00 Beijing Time (UTC+8)** (dispatched deterministically via `workflow_dispatch` to avoid GitHub's best-effort `on: schedule` queue drops) with `LLM_REASONING_EFFORT=max` (auto-falling back gracefully on non-reasoning endpoints) and exits cleanly with zero commits if no novel high-confidence papers are found.
- It updates **only the paper list** (`data/papers.json` and auto-generated Markdown views) without modifying full-text audit artifacts (`data/transfer_audit_151.json`, `data/surveys.json`, or figures).
- Every newly staged paper is tagged `"review_status": "auto_pending"`, rendered in **muted gray** and **pinned at the very top** of every chronological and category list in both `README.md` / `docs/by_*.md` and the Web Paper Explorer (`docs/index.html`) until maintainers complete a full-text check and promote it to `"verified"`.
- After `scripts/validate_data.py` passes with 0 errors, the workflow commits and pushes directly to `main` (updating `README.md` and the live Web Explorer immediately) while publishing the full Accepted / Rejected audit table to the GitHub Actions run Summary page.
