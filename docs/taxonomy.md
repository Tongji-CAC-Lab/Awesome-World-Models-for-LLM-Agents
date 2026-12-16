# Operational Scope, Three-Axis Taxonomy, and Causal Evidence Framework

This document summarizes the formal analytical framework used across our ACM Computing Surveys manuscript (*"World Models in LLM-Based Agents: Substrates, Coupling, Consumption, and Evidence"*, frozen manuscript snapshot `N = 441` through `2026-12-09`; continuously updated living full-text corpus `N = 460` through `2026-12-16`) and enforced by [`data/schema.json`](../data/schema.json) and [`scripts/llm_paper_triage.py`](../scripts/llm_paper_triage.py).

---

## 1. Two Joint Operational Inclusion Criteria

We formalize interactive environments as a partially observable Markov decision process (POMDP) `E = (S, A, O, T, Omega, R)` with hidden state `s_t`, partial observation `o_t`, history `h_t = (o_{0:t}, a_{0:t-1})`, and a generalized world-model operator:

```text
y_t = M_phi(h_t, a_{t:t+H-1})
```

Following a systematic search and screening protocol adapted from PRISMA 2020 (living corpus through `2026-12-16`: `460` full-text verified empirical studies — `388` method systems + `72` evaluation/probing studies; `183` peer-reviewed + `277` preprints [`60.2%`]; `218` trained world models [`47.4%`]; frozen manuscript snapshot `N = 441` through `2026-12-09`), every included study must satisfy **both** operational criteria simultaneously:

| Criterion | Formal Anchor | Included | Explicitly Excluded |
| :--- | :--- | :--- | :--- |
| **1. Substantive LLM/VLM Agent Host** | Policy `pi_theta` | LLM or VLM handles state interpretation, planning, action selection, or policy learning | Classical non-LLM RL controllers (MuJoCo/Atari MBRL); host-less video/3D world generators without an LLM/VLM planning or evaluation loop |
| **2. Actionable World Modeling** | Operator `M_phi` | Explicit runtime module or predictive training objective maintaining latent state (`H = 0`), forward transitions (`H >= 1`), adaptive actors, or executable laws | Static RAG or episodic memory (unless augmented with transition graphs or forecast retrieval); standard VLA/policies lacking predictive objectives; offline environment factories with no agent consumer loop |

---

## 2. Why Three Orthogonal Mechanism Axes?

Modality-based and text-lifecycle taxonomies leave orthogonal design distinctions entangled, as three contrast pairs illustrate (Section 2.3):

- **Same Substrate, Opposite Consumers:** *WebDreamer* and *MENSA* both prompt LLMs for short natural-language rollouts, yet WebDreamer feeds forecasts to an action ranker whereas MENSA uses them as retrieval query keys over past experience.
- **Same Planning Goal, Opposite Coupling:** *WebDreamer* runs costly online branching rollouts at test time, whereas *AAWM*, *PaW*, and *STP* internalize dynamics during training for **zero** explicit deployment calls.
- **Same Visual Dynamics, Different Parameter Binding:** *VLMPC* queries a decoupled external video predictor (`φ ∩ θ = ∅`), whereas *Agima* fuses image prediction and action decoding in shared weights.

We enforce a **two-tier granularity rule**: corpus statistics and failure frequencies deduplicate strictly at the unique-paper level (`N = 460`), while mechanistic analyses operate over `(substrate, coupling, consumption)` configurations with **multi-label Axis III coding** so multi-role systems (*PRISM*, *WorldEvolver*, *Agima*) are represented faithfully across every active pathway.

---

## 3. Axis I: Representational Substrates & Temporal Horizons (Table 3)

Separates four modeling targets (beliefs, passive dynamics, adaptive actors, executable laws) and **current-state filtering (`H = 0`)** from **forward action-conditioned forecasting (`H >= 1`)** across **9 explicit substrates** (`369` symbolic/programmatic + `86` non-text/perceptual = `455` explicit) plus **`5` prompt-only implicit evaluation probes** (`N = 460` total). Within-row `Trained` shares measure the percentage of papers in each row that train a world model (`218 / 460 = 47.4%` overall).

| Substrate Family | `n` | Trained (`%`) | Typical Horizon | Consumer Fit & Primary Bottleneck |
| :--- | :---: | :---: | :---: | :--- |
| **Natural Language & DOM Observations** | 59 | 43 (73%) | `H >= 1` | Open-domain loops via pretrained priors; context bloat & verbal hallucination |
| **Structured Text & Schemas** | 87 | 42 (48%) | `H = 0` / `H >= 1` | Typed ranking & tool state tracking; omits hidden backend state |
| **State Deltas** | 37 | 28 (76%) | `H >= 1` | Low-token sparse state updates (`Delta s_t`); unmodeled side effects & recursive drift |
| **Symbolic Graphs** | 62 | 12 (19%) | `H = 0` / `H >= 1` | Queryable topology, formal queries, DTMC bounds; extraction & maintenance drift |
| **Explicit Belief Carriers** | 55 | 20 (36%) | `H = 0` | Present-state Bayesian filtering & ToM tracking; uncalibrated likelihoods |
| **Executable Code & PDDL** | 69 | 17 (25%) | `H >= 1` | Exact deterministic replay & formal search; rare edge-case omission |
| **Pixel / Video Rollouts** | 33 | 19 (58%) | `H >= 1` | Visual manipulation & GUI grounding; steep latency & fidelity–utility paradox |
| **3D / Active-View / Physics** | 14 | 7 (50%) | `H >= 1` | Occluded 3D navigation & physical contact vetting; rigid backend coupling |
| **Latent & Visual Features** | 39 | 30 (77%) | `H >= 1` | Compact token compression & fast closed-loop control; limited auditability |
| **Prompt-Only Implicit Probes** | 5 | 0 (0%) | Diagnostic | Isolates innate LLM transition priors without wrappers (evaluation-only cohort) |

---

## 4. Axis II: Acquisition, Coupling Topologies & Online Revision (Table 4)

Knowledge enters `M_phi` via four acquisition paradigms (prompting/retrieval priors, standalone trajectory tuning or RL, programmatic/neuro-symbolic synthesis, and joint world–action or auxiliary training), which map **many-to-many** onto four architectural binding topologies (`N = 460` mutually exclusive papers):

| Coupling Topology | Parameter Binding | `n` | Modularity | Test-Time WM Cost | Causal Attribution | Post-Deployment Revision |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Decoupled External Engine** | `φ ∩ θ = ∅` | 287 | High | External call / simulator latency | High (clean swap/ablation) | Non-parametric patching / adapter routing / code repair |
| **Shared-Backbone Loop** | `φ = θ` | 102 | Medium | High in-context rollout tokens | Medium (shared-prior bias) | Frozen prompts or episodic/semantic context patching |
| **Deployment-Free Internalized** | `φ → θ` | 50 | Low | **Zero** explicit WM calls | Low (weight entangled) | Replay fine-tuning / post-training |
| **Hybrid / Co-Evolution** *(Table 4: Symbiotic Co-Evolution)* | `φ ↔ θ (iter./hyb.)` | 21 | Medium | Adaptive / gated | Medium (coupled drift) | Alternating live–simulated co-training |

Post-deployment revision spans three regimes (Section 4.3): **frozen deployment**, **non-parametric online patching** (rules, memories, PDDL/Python code, hyperedges), and **replay fine-tuning / test-time adapter routing**.

---

## 5. Axis III: Functional Consumption Pathways (Section 5)

Applies to the **388 method systems** (multi-label; the **72 dedicated evaluation studies** are audited separately in Section 6):

1. **Epistemic Grounding & Retrieval (Sec. 5.1):** Injects `H = 0` belief posteriors (*BB-WM*, *PRISM*), tracks latent human/partner Theory-of-Mind, or uses predicted rollouts as retrieval query keys (*MENSA*).
2. **Deliberative Foresight & Search (Sec. 5.2):** Simulates candidate actions for value ranking, MCTS/MPC planning, active 3D viewpoint selection (*RAP*, *WebDreamer*, *VLMPC*, *MindJourney*), and selective **Value-of-Computation (VoC) gating** (`Eq. (4)`):
   ```text
   VoC(h_t; pi_theta, M_phi) = E[ u(pi_theta(h_t, y_t)) - u(pi_theta(h_t)) ] - alpha * c_sim(H, K)
   ```
   where `u(⋅)` is single-step risk-adjusted utility, `c_sim(H, K)` measures rollout token/latency cost at horizon `H` and branching width `K`, and `alpha > 0` weights budget (*WorldEvolver*, *EnvProbe*).
3. **Safety Guardrails & Recovery (Sec. 5.3):** Pre-commit risk vetting and hard vetoes (*SafePred*, *DreamGuard*, *PASE*, *MedLean*), formal probabilistic monitoring (*ProbGuard*), physical contact checks (*SIMPACT*), and post-execution discrepancy recovery (*WorldEvolver*).
4. **Training, Surrogate RL & Co-Evolution (Sec. 5.4):** Synthesizes trajectories and resettable RL sandboxes (*DreamGym*, *AWM*, *SWE-World*), internalizes dynamics into policy weights (*PaW*, *AAWM*, *STP*, *MIRAGE*, *WorldVLM*, *PLAR*), or co-evolves policy and simulator (*WebEvolver*, *CoMAP*, *CoWISE*).

---

## 6. Four-Stage Causal Attribution Chain, Failure Regimes & Rigor Audit (Section 6)

Our audit exposes the **Fidelity–Utility Paradox**: higher open-loop predictive accuracy does not automatically improve closed-loop control. Every study is positioned along four causal stages:

```text
Stage 1: Intrinsic Predictive Fidelity        [285 / 460 = 62.0% report]
   └──> Stage 2: Consumer Utilization         [targeted interventional audits; report–action gap]
           └──> Stage 3: Compute-Matched Downstream Utility  [413 / 460 = 89.8% report]
                   └──> Stage 4: Cross-Dynamics Transfer     [305 / 460 = 66.3% run OOD splits]
```

### Formal Utility Decomposition at Matched Budget `B` (`Eq. (5)`)

```text
Delta U_WM(B) = U(pi_theta, M_phi; B) - U(pi_theta^MF; B)
              = [ U(pi_theta, M_phi; B) - U(pi_theta, M*; B) ]   (Term 1: consumer-mediated fidelity deficit)
              + [ U(pi_theta, M*; B)    - U(pi_theta^MF; B)  ]   (Term 2: host utilization gain under oracle M*)
```

For future studies, our **Four-Arm Controlled Protocol** reports: (1) reactive baseline `pi_theta^react`, (2) matched model-free thinking `pi_theta^MF(B)`, (3) world-model system `(pi_theta, M_phi; B)` with fidelity and absolute cost, and (4) oracle upper bound `(pi_theta, M*; B)` where feasible — substituting true training transitions or interventional latent probes for deployment-free internalized policies.

### Five Recurring Degradation Regimes (Section 6.3, multi-label over `N = 460`)

Across the living corpus, `436` papers (`94.8%`) report empirical negative results and `23` note qualitative caveats (`459` overall):

1. **Compute, Latency, and Context Overhead:** `102` papers (`22.2%`) — single most frequent failure (*Cost*).
2. **Hallucination, Illegal Transitions, and Coverage Gaps:** hallucination / illegal transitions `83` (`18.0%`) and low state–action coverage `39` (`8.5%`) (*Halluc./Cov.*).
3. **Rollout Drift, Decay, OOD Shift, and Staleness:** rollout drift `89` (`19.3%`), OOD failure `80` (`17.4%`), long-horizon decay `76` (`16.5%`) (*Drift/OOD*), plus explicit model staleness `11` (`2.4%`).
4. **Counter-Intuitive Degradation and Training Collapse:** training instability/collapse `78` (`17.0%`) and counter-intuitive performance drop `75` (`16.3%`) (*Collapse*).
5. **Judge Bias and Oracle Reliance:** judge bias `59` (`12.8%`) and external oracle reliance `56` (`12.2%`) (*Bias/Oracle*).

### Four-Check Methodological Rigor Audit (Section 6.4)

| Rigor Check | Method Systems (`n = 388`) | Full Corpus (`N = 460`) |
| :--- | :---: | :---: |
| Paired intrinsic fidelity + downstream utility (`both_layers`) | 216 (55.7%) | 242 (52.6%) |
| Oracle upper-bound control (`oracle_upper_bound`) | 98 (25.3%) | 122 (26.5%) |
| Compute / cost accounting mention (`cost_accounting`) | 256 (66.0%) | 294 (63.9%) |
| Multi-seed variance or statistical test (`stats_rigor`) | 173 (44.6%) | 213 (46.3%) |
| **Passes all 4 checks (`4 / 4`)** | **35 (9.0%)** | **43 (9.3%)** |

Peer-reviewed studies (`n = 183`, mean `1.80 / 4`) and preprints (`n = 277`, mean `1.95 / 4`) show no statistically significant difference (`Mann–Whitney U = 23,624.5, p = 0.204`), matching at `2.02` vs. `2.03` within `2026` (`p = 0.963`; all yearly `p >= 0.59`).

---

## 7. Cross-Domain Transferability Audit (Section 7.5)

Released in [`data/transfer_audit_151.json`](../data/transfer_audit_151.json), we extract **`618` role placements** (`538` method + `80` evaluation) across **`28` recurring mechanism families** and deduplicate them into **`151` unique mechanism configurations** along `phase:step:siteAnchor:role:relation:mechanismFamily`:

- **Interface generality:** `85` **General** (`56.3%`) vs. `66` **Conditional** (`43.7%`).
- **Backend / dynamics binding:** `0` certified cross-engine transfers (`3` explicitly single-backend locked [`2.0%`]; `148` cross-backend untested [`98.0%`]).

---

## 8. Six Open Research Frontiers (Section 8)

1. **Decision-Sufficient and Multi-Scale World Representations** (Sec. 8.1)
2. **Causal Utilization of Internalized World Knowledge** (Sec. 8.2)
3. **Consumer-Aware Selective Lookahead and Compute Allocation** (Sec. 8.3)
4. **Closed-Loop Bias Amplification and Safety in Co-Evolution** (Sec. 8.4)
5. **Decision-Relevant Model Validation and Drift Attribution** (Sec. 8.5)
6. **Genuine Dynamics Generalization Beyond Interface Transfer** (Sec. 8.6)
