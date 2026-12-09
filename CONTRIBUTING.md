# Contributing to Awesome World Models for LLM-Based Agents

Thank you for helping keep the empirical knowledge base behind **"World Models in LLM-Based Agents: Substrates, Coupling, Consumption, and Evidence"** accurate and up to date.

Because `README.md` and `docs/{by_domain,by_coupling,by_consumption,survey_analysis}.md` are **100% auto-generated from `data/papers.json`**, adding a paper takes less than two minutes and never creates messy Markdown merge conflicts.

---

## Eligibility Check (Two Joint Inclusion Criteria)

Before submitting a paper, verify that it satisfies **both** operational criteria from [docs/taxonomy.md](docs/taxonomy.md):

1. **Substantive LLM/VLM Agent Host (`pi_theta`):** An LLM or VLM handles state interpretation, planning, action selection, or policy learning.
   - *Excluded:* Non-LLM classical RL controllers (e.g., MuJoCo/Atari MBRL) and host-less video generators without an LLM/VLM agent loop.
2. **Actionable World Modeling (`M_phi`):** A runtime module or predictive training objective maintains an actionable representation of latent state (`H=0`), action-conditioned transitions (`H>=1`), adaptive actors, or executable laws.
   - *Excluded:* Static RAG / episodic memory (unless augmented with transition graphs or forecast-driven retrieval), standard VLA/policies without predictive dynamics objectives, offline environment factories with no agent consumer loop, and non-empirical position drafts.

---

## Path 1: Submit via GitHub Issue Form (No Code, 1 Minute)

Open a new issue using the **[Submit a Paper](.github/ISSUE_TEMPLATE/submit-paper.yml)** form with the paper's arXiv/DOI URL, venue, and 3-axis classification. Maintainers will verify and merge it into `data/papers.json`.

---

## Path 2: Manual Pull Request (2 Minutes)

1. **Fork & clone** the repository.
2. **Add your paper entry** to the `papers` array in [`data/papers.json`](data/papers.json) conforming strictly to [`data/schema.json`](data/schema.json):
   ```json
   {
     "id": "arxiv:2611.01234",
     "title": "Exact Verified Paper Title",
     "short_name": "Acronym",
     "authors": ["First Author", "Second Author"],
     "year": 2026,
     "venue": "ICLR 2026",
     "pub_track": "peer_reviewed",
     "url": "https://arxiv.org/abs/2611.01234",
     "arxiv_id": "2611.01234",
     "doi": "",
     "scope_group": "method_system",
     "cited_in_survey": false,
     "bib_key": null,
     "flagship": false,
     "non_text_verified": false,
     "axis1_substrate": "State Deltas",
     "axis2_coupling": "Decoupled External Engine",
     "axis3_consumption": ["Deliberative Foresight & Search"],
     "domain_group": "Digital & Software-Mediated Worlds",
     "domain": "Web / GUI / OS",
     "eval_role": "none",
     "summary": "Concise single-sentence English summary without '|' characters.",
     "added_date": "2026-12-05"
   }
   ```
3. **Update `metadata` counters** in `data/papers.json` (`total_papers`, `method_systems` / `evaluation_studies`, `peer_reviewed` / `preprints`, `verified_non_text_studies`, plus `non_text_substrate_total` / `trained_world_models` when applicable).
4. **Regenerate Markdown & validate locally** (Python 3.10+, zero external dependencies required):
   ```bash
   python -X utf8 scripts/build_readme.py
   python -X utf8 scripts/validate_data.py
   ```
5. **Open a Pull Request** targeting `main`. CI (`.github/workflows/ci-validate.yml`) will automatically verify schema compliance, zero duplicates, valid URLs, companion table/audit integrity (`data/surveys.json` and `data/transfer_audit_145.json`), and README sync.

> **Do not edit `README.md` or auto-generated `docs/*.md` views manually** — CI fails if generated Markdown diverges from `data/papers.json`.

---

## Path 3: Run the LLM Paper Radar Locally

To test or run our automated arXiv + HuggingFace Daily Papers triage pipeline locally (see [docs/auto_update_architecture.md](docs/auto_update_architecture.md)):

```bash
# Offline self-test (no API key or network needed)
python -X utf8 scripts/llm_paper_triage.py --dry-run

# Fetch and deduplicate recent arXiv / HF candidates without LLM calls
python -X utf8 scripts/llm_paper_triage.py --fetch-only --days 14

# Run full LLM screening & coding (OpenAI-compatible, Gemini, or Anthropic)
export LLM_PROVIDER=openai          # or: gemini | anthropic
export LLM_MODEL=gpt-4o-mini        # or: gemini-2.5-flash | claude-3-5-haiku-latest
export OPENAI_API_KEY="sk-..."      # or: GEMINI_API_KEY / ANTHROPIC_API_KEY
python -X utf8 scripts/llm_paper_triage.py --days 14 --report-out triage_report.md
```

---

## Maintainer Note: First-Time GitHub Publication

This workspace is intentionally maintained without nested `.git` metadata inside synced cloud storage. To initialize and publish to a clean GitHub repository:

```bash
git init -b main
git add . && git commit -m "feat: initial 433-paper companion release for ACM CSUR world models survey"
git remote add origin https://github.com/Tongji-CAC-Lab/Awesome-World-Models-for-LLM-Agents.git && git push -u origin main
```

After pushing, enable repository secrets (`OPENAI_API_KEY`, `GEMINI_API_KEY`, or `ANTHROPIC_API_KEY`) and optional repository variables (`LLM_PROVIDER`, `LLM_MODEL`) under **Settings → Secrets and variables → Actions** to activate the scheduled Draft PR radar in [`.github/workflows/agent-paper-radar.yml`](.github/workflows/agent-paper-radar.yml).
