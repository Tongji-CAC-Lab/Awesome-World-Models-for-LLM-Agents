<!-- AUTO-GENERATED FILE: Do not edit docs/survey_analysis.md manually. Edit data/papers.json and run `python scripts/build_readme.py`. -->

# Quantitative Corpus Audit, Failure Regimes & Transferability

Detailed figures and empirical findings accompanying our **441-paper corpus** (`371` method systems + `70` evaluation studies, cutoff `2026-12-09`). For formal POMDP definitions and equations, see [taxonomy.md](taxonomy.md). Return to [README.md](../README.md).

---

## 1. Multi-Label Three-Axis Taxonomy Architecture

<p align="center">
  <img src="../assets/taxonomy.png" alt="Three-axis taxonomy and routing architecture" width="90%"/>
</p>
<p align="center"><em>Three orthogonal mechanism axes (left), cross-axis routing of WebDreamer, MENSA, VLMPC, WorldVLA, and PaW/AAWM (right), and separated evaluation and world-regime audits (bottom).</em></p>

- **Non-Text Substrates vs. Conservative Method Tag:** Table 3 counts **`77`** studies whose primary substrate is non-text (`27` Pixel/Video + `11` 3D/Physics + `37` Latent). Within those, **`50`** carry the conservative `non_text_verified` method tag in `data/papers.json` (excluding diagnostic video benchmarks and non-visual text latents).
- **Trained World Models:** **`207 / 441` (`46.9%`)** train a dedicated world model or auxiliary dynamics objective.

---

## 2. Four-Stage Attribution Chain & Failure Regimes

`Stage 1: Intrinsic Fidelity (61.7%)` → `Stage 2: Consumer Utilization (Report–Action Gap)` → `Stage 3: Compute-Matched Utility (90.0%)` → `Stage 4: Cross-Dynamics Transfer (65.5% OOD splits)`

<p align="center">
  <img src="../assets/attribution_failures.png" alt="Attribution chain, rigor score distribution, and empirical failure modes" width="96%"/>
</p>

### Four-Check Methodological Rigor Audit

| Rigor Check (`0–4` Score) | Method Systems (`n = 371`) | Full Corpus (`N = 441`) |
| :--- | :---: | :---: |
| Paired intrinsic fidelity + downstream utility (`both_layers`) | 206 (55.5%) | 232 (52.6%) |
| Oracle upper-bound control (`oracle_upper_bound`) | 90 (24.3%) | 113 (25.6%) |
| Compute / cost accounting mention (`cost_accounting`) | 241 (65.0%) | 277 (62.8%) |
| Multi-seed variance or significance test (`stats_rigor`) | 164 (44.2%) | 203 (46.0%) |
| **Passes all 4 checks (`4 / 4`)** | **31 (8.4%)** | **39 (8.8%)** |

Peer-reviewed (`n = 181`, mean `1.78/4`) vs. preprints (`n = 260`, mean `1.93/4`): Mann–Whitney `U = 21,963.0, p = 0.220` (within 2026: `1.99` vs. `2.01`, `p = 0.866`; all yearly `p >= 0.58`).

### Five Recurring Degradation Regimes (Multi-Label, `N = 441`)

Across the corpus, **418 papers (`94.8%`)** report empirical negative results and **22** note qualitative caveats (**440** overall):

| Degradation Regime | Multi-Label Counts | Core Failure Mechanism |
| :--- | :--- | :--- |
| **Compute, Latency, and Context Overhead** | `95` (21.5%) | Branching lookahead & verbose rollouts saturate budgets; single most frequent failure |
| **Hallucination, Illegal Transitions, and Coverage Gaps** | Halluc.: `82` (18.6%); Low cov.: `38` (8.6%) | Fabricated UI widgets, error-path optimism bias, omitted rare rules |
| **Rollout Drift, Decay, OOD Shift, and Staleness** | Drift: `86` (19.5%); Decay: `72` (16.3%); OOD: `71` (16.1%); Staleness: `10` (2.3%) | Recursive rollout compounding, belief inertia, non-stationary shift |
| **Counter-Intuitive Degradation and Training Collapse** | Perf. drop: `74` (16.8%); Collapse: `73` (16.6%) | Reward hacking, under-budgeted latent refinement, host forecast misuse |
| **Judge Bias and Oracle Reliance** | Judge bias: `55` (12.5%); Oracle: `52` (11.8%) | Fragile LLM-as-Judge compliance bias, privileged resets, ground-truth state leaks |

---

## 3. Domain Profiles & 147-Configuration Transferability Audit

<p align="center">
  <img src="../assets/domains_transfer.png" alt="Domain structural profile and 147-configuration transferability audit" width="96%"/>
</p>

Released in [`data/transfer_audit_147.json`](../data/transfer_audit_147.json), aggregating **`580` role placements** (`503` method + `77` eval) across **`28` mechanism families** into **`147` deduplicated configurations**:

| Audit Dimension | Category | Count | Share | Interpretation |
| :--- | :--- | :---: | :---: | :--- |
| **Interface Generality** | General (`G`) | **82** | 55.8% | Reusable role schema (ranking, VoC gating, risk vetting) |
| **Interface Generality** | Conditional (`C`) | **65** | 44.2% | Depends on domain-specific substrate/physics structure |
| **Cross-Backend Binding** | Single-Backend Locked | **3** | 2.0% | Explicitly bound to one simulator or domain engine |
| **Cross-Backend Binding** | Cross-Backend Untested | **144** | 98.0% | No certified evaluation under altered transition dynamics/engines |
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
| **Li et al. (This Survey)** | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |

<sub><sup>&#42;</sup>Li et al. (2026) restrict exposed transition interfaces to text. <sup>†</sup>Chen et al. (2026) cover 2D GUIs rather than 3D physical scenes. <sup>‡</sup>Huang et al. (2026) adopt a builder-centric rather than consumer-centric lens. <sup>◇</sup>Coupling rating reflects non-LLM robotic/VLA controllers.</sub>

> *Extended inline entry in `data/surveys.json`:* [Li et al. (*Code World Models: Architectures, Capabilities, and Evaluation*, arXiv 2026)](https://arxiv.org/abs/2612.01249).
