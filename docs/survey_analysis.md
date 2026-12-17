<!-- AUTO-GENERATED FILE: Do not edit docs/survey_analysis.md manually. Edit data/papers.json and run `python scripts/build_readme.py`. -->

# Quantitative Corpus Audit, Failure Regimes & Transferability

Detailed figures and empirical findings accompanying our **460-paper full-text audited corpus** (`388` method systems + `72` evaluation studies; frozen manuscript snapshot: `N = 441` through `2026-12-09`). Automated Paper Radar additions (`auto_pending`) update only the paper listings and are folded into this full-text audit during periodic maintainer verification. For formal POMDP definitions and equations, see [taxonomy.md](taxonomy.md). Return to [README.md](../README.md).

---

## 1. Multi-Label Three-Axis Taxonomy Architecture

<p align="center">
  <img src="../assets/taxonomy.png" alt="Three-axis taxonomy and routing architecture" width="90%"/>
</p>
<p align="center"><em>Three orthogonal mechanism axes (left), cross-axis routing of WebDreamer, MENSA, VLMPC, WorldVLA, and PaW/AAWM (right), and separated evaluation and world-regime audits (bottom).</em></p>

- **Non-Text Substrates vs. Conservative Method Tag:** The full-text audited corpus counts **`86`** studies whose primary substrate is non-text (`33` Pixel/Video + `14` 3D/Physics + `39` Latent). Within those, **`57`** carry the conservative `non_text_verified` method tag in `data/papers.json` (excluding diagnostic video benchmarks and non-visual text latents).
- **Trained World Models:** **`218 / 460` (`47.4%`)** train a dedicated world model or auxiliary dynamics objective.

---

## 2. Four-Stage Attribution Chain & Failure Regimes

`Stage 1: Intrinsic Fidelity (62.0%)` → `Stage 2: Consumer Utilization (Report–Action Gap)` → `Stage 3: Compute-Matched Utility (89.8%)` → `Stage 4: Cross-Dynamics Transfer (66.3% OOD splits)`

<p align="center">
  <img src="../assets/attribution_failures.png" alt="Attribution chain, rigor score distribution, and empirical failure modes" width="96%"/>
</p>
<p align="center"><em>Figure reflects the frozen manuscript snapshot (<code>N = 441</code> through <code>2026-12-09</code>); tables below reflect the live <code>N = 460</code> full-text corpus through <code>2026-12-16</code>.</em></p>

### Four-Check Methodological Rigor Audit

| Rigor Check (`0–4` Score) | Method Systems (`n = 388`) | Full Corpus (`N = 460`) |
| :--- | :---: | :---: |
| Paired intrinsic fidelity + downstream utility (`both_layers`) | 216 (55.7%) | 242 (52.6%) |
| Oracle upper-bound control (`oracle_upper_bound`) | 98 (25.3%) | 122 (26.5%) |
| Compute / cost accounting mention (`cost_accounting`) | 256 (66.0%) | 294 (63.9%) |
| Multi-seed variance or significance test (`stats_rigor`) | 173 (44.6%) | 213 (46.3%) |
| **Passes all 4 checks (`4 / 4`)** | **35 (9.0%)** | **43 (9.3%)** |

Peer-reviewed (`n = 183`, mean `1.80/4`) vs. preprints (`n = 277`, mean `1.95/4`): Mann–Whitney `U = 23,624.5, p = 0.204` (within 2026: `2.02` vs. `2.03`, `p = 0.963`; all yearly `p >= 0.59`).

### Five Recurring Degradation Regimes (Multi-Label, `N = 460`)

Across the living corpus, **436 papers (`94.8%`)** report empirical negative results and **23** note qualitative caveats (**459** overall):

| Degradation Regime | Multi-Label Counts | Core Failure Mechanism |
| :--- | :--- | :--- |
| **Compute, Latency, and Context Overhead** | `102` (22.2%) | Branching lookahead & verbose rollouts saturate budgets; single most frequent failure |
| **Hallucination, Illegal Transitions, and Coverage Gaps** | Halluc.: `83` (18.0%); Low cov.: `39` (8.5%) | Fabricated UI widgets, error-path optimism bias, omitted rare rules |
| **Rollout Drift, Decay, OOD Shift, and Staleness** | Drift: `89` (19.3%); OOD: `80` (17.4%); Decay: `76` (16.5%); Staleness: `11` (2.4%) | Recursive rollout compounding, belief inertia, non-stationary shift |
| **Counter-Intuitive Degradation and Training Collapse** | Collapse: `78` (17.0%); Perf. drop: `75` (16.3%) | Reward hacking, under-budgeted latent refinement, host forecast misuse |
| **Judge Bias and Oracle Reliance** | Judge bias: `59` (12.8%); Oracle: `56` (12.2%) | Fragile LLM-as-Judge compliance bias, privileged resets, ground-truth state leaks |

---

## 3. Domain Profiles & 151-Configuration Transferability Audit

<p align="center">
  <img src="../assets/domains_transfer.png" alt="Domain structural profile and transferability audit" width="96%"/>
</p>
<p align="center"><em>Figure reflects the frozen manuscript snapshot (<code>N = 441</code>, 147 configs); live 151-configuration table below is generated directly from <code>data/transfer_audit_151.json</code>.</em></p>

Released in [`data/transfer_audit_151.json`](../data/transfer_audit_151.json), aggregating **`618` role placements** (`538` method + `80` eval) across **`28` mechanism families** into **`151` deduplicated configurations**:

| Audit Dimension | Category | Count | Share | Interpretation |
| :--- | :--- | :---: | :---: | :--- |
| **Interface Generality** | General (`G`) | **85** | 56.3% | Reusable role schema (ranking, VoC gating, risk vetting) |
| **Interface Generality** | Conditional (`C`) | **66** | 43.7% | Depends on domain-specific substrate/physics structure |
| **Cross-Backend Binding** | Single-Backend Locked | **3** | 2.0% | Explicitly bound to one simulator or domain engine |
| **Cross-Backend Binding** | Cross-Backend Untested | **148** | 98.0% | No certified evaluation under altered transition dynamics/engines |
| **Cross-Backend Binding** | Certified Cross-Engine | **0** | 0.0% | Interface reuse remains conflated with dynamics generalization |

---

## 4. Related Surveys Coverage Matrix

Legend: `●` Primary / strict | `◐` Partial / mixed | `–` Not covered.

| Survey (Venue / Year) | LLM Host | Symb. | Vis./3D | Latent | Coupling | Consump. | Evidence Audit | Dig. | Emb. | Soc./Sci. |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| *Directly Overlapping Agent-WM Surveys* | | | | | | | | | | |
| [Li et al.](https://doi.org/10.1109/tsmc.2026.3756266) (TSMC'26) | ● | ● | –<sup>*</sup> | ◐ | ◐ | ◐ | ◐ | ● | ◐ | ◐ |
| [Chen et al.](https://doi.org/10.20944/preprints202611.0462.v1) (Prepr.'26) | ◐ | ● | ◐<sup>†</sup> | ● | ◐ | ◐ | ◐ | ● | – | – |
| [Wasi et al.](https://doi.org/10.18653/2026.findings-aacl.80) (AACL Find.'26) | ◐ | ● | ● | ● | ◐ | ◐ | – | ● | ● | ◐ |
| [Huang et al.](https://doi.org/10.20944/preprints202611.2760.v1) (Prepr.'26) | ● | ● | ◐ | ◐ | ◐ | –<sup>‡</sup> | ◐ | ● | ● | ● |
| [Trigule](https://doi.org/10.55041/isjem07832) (ISJEM'26) | ◐ | ◐ | ◐ | ◐ | – | – | – | ◐ | ◐ | – |
| *Overarching & Adjacent Surveys* | | | | | | | | | | |
| [Ding et al.](https://doi.org/10.1145/3746449) (CSUR'25) | ◐ | ◐ | ● | ● | – | – | – | ◐ | ● | ◐ |
| [Zhang et al.](https://doi.org/10.1145/3794858) (CSUR'26) | ● | – | – | – | – | – | – | ● | ◐ | ◐ |
| [Hou et al.; Geng et al.](https://doi.org/10.1177/02783649261488980) (IJRR'26; Prepr.'26) | – | – | ● | ● | ●<sup>◇</sup> | ◐ | ◐ | – | ● | – |
| [Chu et al.; Li et al.](https://arxiv.org/abs/2604.22748) (Prepr.'26) | ◐ | ● | ● | ● | ◐ | ◐ | ◐ | ● | ● | ● |
| [**Li et al. (This Survey)**](https://www.preprints.org/manuscript/202612.1878) (Prepr.'26) | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |

<sub><sup>&#42;</sup>Li et al. (2026) restrict exposed transition interfaces to text. <sup>†</sup>Chen et al. (2026) cover 2D GUIs rather than 3D physical scenes. <sup>‡</sup>Huang et al. (2026) adopt a builder-centric rather than consumer-centric lens. <sup>◇</sup>Coupling rating reflects non-LLM robotic/VLA controllers.</sub>

> *Extended inline entry in `data/surveys.json`:* [Li et al. (*Code World Models: Architectures, Capabilities, and Evaluation*, arXiv 2026)](https://arxiv.org/abs/2612.01249).
