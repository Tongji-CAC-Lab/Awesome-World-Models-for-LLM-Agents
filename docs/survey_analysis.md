<!-- AUTO-GENERATED FILE: Do not edit docs/survey_analysis.md manually. Edit data/papers.json and run `python scripts/build_readme.py`. -->

# Quantitative Corpus Audit, Failure Regimes & Transferability

Detailed figures and empirical findings accompanying our **443-paper corpus** (`373` method systems + `70` evaluation studies, cutoff `2026-12-09`). For formal POMDP definitions and equations, see [taxonomy.md](taxonomy.md). Return to [README.md](../README.md).

---

## 1. Multi-Label Three-Axis Taxonomy Architecture

<p align="center">
  <img src="../assets/taxonomy.png" alt="Three-axis taxonomy and routing architecture" width="90%"/>
</p>
<p align="center"><em>Three orthogonal mechanism axes (left), cross-axis routing of WebDreamer, MENSA, VLMPC, WorldVLA, and PaW/AAWM (right), and separated evaluation and world-regime audits (bottom).</em></p>

- **Non-Text Substrates vs. Conservative Method Tag:** Table 3 counts **`78`** studies whose primary substrate is non-text (`27` Pixel/Video + `11` 3D/Physics + `37` Latent). Within those, **`48`** carry the conservative `non_text_verified` method tag in `data/papers.json` (excluding diagnostic video benchmarks and non-visual text latents).
- **Trained World Models:** **`203 / 443` (`45.8%`)** train a dedicated world model or auxiliary dynamics objective.

---

## 2. Four-Stage Attribution Chain & Failure Regimes

`Stage 1: Intrinsic Fidelity (61.2%)` → `Stage 2: Consumer Utilization (Report–Action Gap)` → `Stage 3: Compute-Matched Utility (89.6%)` → `Stage 4: Cross-Dynamics Transfer (65.6% OOD splits)`

<p align="center">
  <img src="../assets/attribution_failures.png" alt="Attribution chain, rigor score distribution, and empirical failure modes" width="96%"/>
</p>

### Four-Check Methodological Rigor Audit

| Rigor Check (`0–4` Score) | Method Systems (`n = 365`) | Full Corpus (`N = 433`) |
| :--- | :---: | :---: |
| Paired intrinsic fidelity + downstream utility (`both_layers`) | 201 (55.1%) | 225 (52.0%) |
| Oracle upper-bound control (`oracle_upper_bound`) | 85 (23.3%) | 107 (24.7%) |
| Compute / cost accounting mention (`cost_accounting`) | 233 (63.8%) | 268 (61.9%) |
| Multi-seed variance or significance test (`stats_rigor`) | 159 (43.6%) | 197 (45.5%) |
| **Passes all 4 checks (`4 / 4`)** | **29 (7.9%)** | **36 (8.3%)** |

Peer-reviewed (`n = 181`, mean `1.77/4`) vs. preprints (`n = 252`, mean `1.89/4`): Mann–Whitney `U = 21,633.5, p = 0.347` (within 2026: `1.99` vs. `1.97`, `p = 0.941`; all yearly `p >= 0.44`).

### Five Recurring Degradation Regimes (Multi-Label, `N = 433`)

Across the corpus, **409 papers (`94.5%`)** report empirical negative results and **23** note qualitative caveats (**432** overall):

| Degradation Regime | Multi-Label Counts | Core Failure Mechanism |
| :--- | :--- | :--- |
| **Compute, Latency, and Context Overhead** | `89` (20.6%) | Branching lookahead & verbose rollouts saturate budgets; single most frequent failure |
| **Hallucination, Illegal Transitions, and Coverage Gaps** | Halluc.: `81` (18.7%); Low cov.: `35` (8.1%) | Fabricated UI widgets, error-path optimism bias, omitted rare rules |
| **Rollout Drift, Decay, OOD Shift, and Staleness** | Drift: `85` (19.6%); Decay: `68` (15.7%); OOD: `68` (15.7%); Staleness: `9` (2.1%) | Recursive rollout compounding, belief inertia, non-stationary shift |
| **Counter-Intuitive Degradation and Training Collapse** | Perf. drop: `74` (17.1%); Collapse: `71` (16.4%) | Reward hacking, under-budgeted latent refinement, host forecast misuse |
| **Judge Bias and Oracle Reliance** | Judge bias: `50` (11.5%); Oracle: `48` (11.1%) | Fragile LLM-as-Judge compliance bias, privileged resets, ground-truth state leaks |

---

## 3. Domain Profiles & 145-Configuration Transferability Audit

<p align="center">
  <img src="../assets/domains_transfer.png" alt="Domain structural profile and 145-configuration transferability audit" width="96%"/>
</p>

Released in [`data/transfer_audit_145.json`](../data/transfer_audit_145.json), aggregating **`564` role placements** (`491` method + `73` eval) across **`28` mechanism families** into **`145` deduplicated configurations**:

| Audit Dimension | Category | Count | Share | Interpretation |
| :--- | :--- | :---: | :---: | :--- |
| **Interface Generality** | General (`G`) | **81** | 55.9% | Reusable role schema (ranking, VoC gating, risk vetting) |
| **Interface Generality** | Conditional (`C`) | **64** | 44.1% | Depends on domain-specific substrate/physics structure |
| **Cross-Backend Binding** | Single-Backend Locked | **3** | 2.1% | Explicitly bound to one simulator or domain engine |
| **Cross-Backend Binding** | Cross-Backend Untested | **142** | 97.9% | No certified evaluation under altered transition dynamics/engines |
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
