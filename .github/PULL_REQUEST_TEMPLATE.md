## Summary of Changes

<!-- Briefly list added papers, venue updates, or taxonomy corrections. -->

## Operational Inclusion Criteria Checklist

Every added paper must satisfy **both** operational criteria from [`docs/taxonomy.md`](docs/taxonomy.md):

- [ ] **Criterion 1 — Substantive LLM/VLM Agent Host (`pi_theta`):** An LLM or VLM performs state interpretation, planning, action selection, or policy learning (not a host-less video generator or classical non-LLM RL policy).
- [ ] **Criterion 2 — Actionable World Modeling (`M_phi`):** Maintains an actionable latent-state (`H=0`), transition (`H>=1`), adaptive-actor, or executable-law representation consumed for control, safety gating, trajectory synthesis, weight internalization, or dynamics evaluation (not static RAG/episodic memory alone).

## Data & Sync Verification

- [ ] Edited **`data/papers.json`** (do **not** hand-edit `README.md` or `docs/by_domain.md`).
- [ ] Verified canonical paper URL (arXiv abstract or publisher DOI) and author/year metadata directly from the source paper.
- [ ] Updated `metadata` counts and regenerated Markdown via `python scripts/build_readme.py`.
- [ ] Passed all schema, deduplication, link, and sync checks via `python scripts/validate_data.py`.
