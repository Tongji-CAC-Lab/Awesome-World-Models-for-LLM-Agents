<!-- AUTO-GENERATED FILE: Do not edit README.md manually. Edit data/papers.json and run `python scripts/build_readme.py`. -->

<div align="center">
<a href="https://tongji-cac-lab.github.io/Awesome-World-Models-for-LLM-Agents/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
    <img alt="Awesome World Models for LLM-Based Agents" src="assets/banner-light.svg" width="100%">
  </picture>
</a>

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Preprint](https://img.shields.io/badge/Preprint-Preprints.org-b84a27?style=flat-square)](https://www.preprints.org/manuscript/202612.1878) [![Audited Papers](https://img.shields.io/badge/Papers-460-1d6f72?style=flat-square)](#latest-papers) [![Auto-Pending](https://img.shields.io/badge/Auto--Pending-+9-656d76?style=flat-square)](#auto-pending) [![Web Explorer](https://img.shields.io/badge/Web_Explorer-Interactive-1d4f6d?style=flat-square&logo=githubpages&logoColor=white)](https://tongji-cac-lab.github.io/Awesome-World-Models-for-LLM-Agents/) [![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-2d6a4f?style=flat-square)](CONTRIBUTING.md) [![License: MIT](https://img.shields.io/badge/License-MIT-555555?style=flat-square)](LICENSE) [![GitHub Stars](https://img.shields.io/github/stars/Tongji-CAC-Lab/Awesome-World-Models-for-LLM-Agents?style=social)](https://github.com/Tongji-CAC-Lab/Awesome-World-Models-for-LLM-Agents/stargazers)

**460 full-text audited papers** (`388` method systems + `72` evaluation studies | **183** peer-reviewed, **277** preprints) + **9 auto-pending** | **Last updated:** `2026-12-25`

</div>

A continuously updated reading list of empirical research on **world models for LLM- and VLM-based agents** — spanning text, schemas, state deltas, graphs, beliefs, executable code/PDDL, video rollouts, 3D/physics engines, and latent features. Every included paper pairs a **substantive LLM/VLM agent host** with an **actionable world-modeling mechanism** (excluding host-less video generators, non-LLM RL controllers, and static RAG memory).

> 🌐 **Prefer interactive search & filtering?** Open the **[Web Paper Explorer](https://tongji-cac-lab.github.io/Awesome-World-Models-for-LLM-Agents/)** to search full summaries, filter across all three taxonomy axes + domain + year + venue, and copy BibTeX in one click.

1. **Conceptual Framework:** We organize systems along three orthogonal choices — **Substrates** (what representation is predicted), **Coupling** (how the world model binds to the policy), and **Consumption** (how the agent uses predictions) — audited separately for causal utility across domains.

<p align="center">
  <img src="assets/overview.png" alt="Three-axis conceptual overview of world models in LLM-based agents" width="96%"/>
</p>

2. **Corpus Trends & Key Takeaways** *(`N = 460` full-text audited corpus; auto-pending items are excluded from audited statistics until full-text verified — full figures, failure audit, and 151-config transferability tables in [docs/survey_analysis.md](docs/survey_analysis.md))*:

- **Substrates (`N = 460`):** `369` symbolic/programmatic, `86` non-text (`33` pixel/video, `14` 3D/physics, `39` latent), and `5` prompt-only implicit probes.
- **Training & Coupling (`N = 460`):** `218 / 460` (`47.4%`) train a world model; `287` use external engines, `102` share the backbone, `50` internalize dynamics for zero test-time calls, and `21` co-evolve.
- **Evaluation Reality (`N = 460`):** `436` papers (`94.8%`) report empirical negative results (top failure: compute/latency overhead at `22.2%`), and only `43 / 460` (`9.3%`) satisfy all four methodological rigor checks.

<p align="center">
  <img src="assets/corpus_stats.png" alt="Screening funnel, publication growth, and paradigm timeline" width="96%"/>
</p>
<p align="center"><em>Figure reflects the frozen manuscript snapshot (<code>N = 441</code> through <code>2026-12-09</code>); all tables and JSON data reflect the living full-text corpus (<code>N = 460</code> through <code>2026-12-16</code>).</em></p>

## News

- **`[2026-12-16]`** Living full-text corpus update (**`N = 460` full-text verified papers**: `388` method systems + `72` evaluation studies; `183` peer-reviewed + `277` preprints): screened 39 new arXiv/OpenAlex/Crossref/WisPaper candidates from full PDFs, admitting **19 verified papers** (`17` methods + `2` evaluation benchmarks, including *CoWISE*, *HarnessWorld*, *Closure*, *CoMind*, *PLAR*, *WorldEdit*, *EquationsNotNetworks*, *Bri4Dge*, *Steer-S1*, *VTA*, *Advantage-Change Querying*, and NeurIPS 2026 *Social-JEPA / LID-Bench*) and updating the transfer audit to **`151` deduplicated configurations** (`data/transfer_audit_151.json`, `618` placements). Survey manuscript snapshot remains frozen at `N = 441` (`2026-12-09`).
- **`[2026-12-09]`** Full-text corpus update synced with the revised manuscript (**`N = 441` full-text verified papers**: `371` method systems + `70` evaluation studies; `181` peer-reviewed + `260` preprints; 8 new full-text additions after excluding abstract-triage candidates *HAWM* and *GridWorld-VLM* under C1), updated **`147`-configuration transfer audit** (`580` placements), refreshed all figures, and upgraded Li et al. (*Bridging the Agent-World Gap*) to **IEEE TSMC 2026**.
- **`[2026-12-05]`** Released the structured **433-paper survey corpus** ([`data/papers.json`](data/papers.json)) and **145-configuration transfer audit** (upgraded to `147` on `2026-12-09`), organized both **chronologically** and **by taxonomy**.
- **`[Automation]`** Enabled a daily (`09:00 BJT`) GitHub Actions **LLM Paper Radar** ([`docs/auto_update_architecture.md`](docs/auto_update_architecture.md)) that triages new arXiv, HuggingFace Daily, OpenAlex, and Crossref papers (all keyless/free) and auto-syncs validated additions to `main` (paper list only; auto-added entries are pinned at the top of each list in muted gray as `[Auto-Pending]` until full-text verified).
- **`[Preprint]`** Companion survey preprint is now available on **[Preprints.org (202612.1878)](https://www.preprints.org/manuscript/202612.1878)**. Contributions, missing papers, and venue updates are always welcome via [Issue](.github/ISSUE_TEMPLATE/submit-paper.yml) or [PR](CONTRIBUTING.md).

## Citation

If you find our survey or this curated repository helpful, please consider citing our [companion preprint](https://www.preprints.org/manuscript/202612.1878):

```bibtex
@article{li2026worldmodels,
  title   = {World Models in LLM-Based Agents: Substrates, Coupling, Consumption, and Evidence},
  author  = {Li, Yishuo and Zhang, Qi and Wang, Cong and Hu, Liang and Ren, Yunfan and Zhu, Lei and Shen, Heng Tao},
  journal = {Preprints},
  year    = {2026},
  note    = {Preprints.org manuscript 202612.1878},
  url     = {https://www.preprints.org/manuscript/202612.1878}
}
```

---

## Table of Contents

- [**Latest Papers** *(Chronological, newest first)*](#latest-papers)
  - [**Auto-Triaged — Pending Review** (9)](#auto-pending)
  - [**Year 2026** (323)](#year-2026)
  - [**Year 2025** (87)](#year-2025)
  - [**Year 2024** (37)](#year-2024)
  - [**Year 2023** (13)](#year-2023)
- [**Papers by Category** *(Three-Axis Taxonomy)*](#papers-by-category)
  - [**1. Representational Substrates (Axis I)**](#1-representational-substrates-axis-i)
    - [1.1 Natural Language & DOM Observations (59)](#substrate-natural-language-dom)
    - [1.2 Structured Text & Schemas (87 (+1))](#substrate-structured-text-schemas)
    - [1.3 State Deltas (37)](#substrate-state-deltas)
    - [1.4 Symbolic Graphs (62)](#substrate-symbolic-graphs)
    - [1.5 Explicit Belief Carriers (55)](#substrate-explicit-belief-carriers)
    - [1.6 Executable Code & PDDL (69 (+1))](#substrate-executable-code-pddl)
    - [1.7 Pixel / Video Rollouts (33 (+3))](#substrate-pixel-video-rollouts)
    - [1.8 3D / Active-View / Physics (14 (+1))](#substrate-3d-active-view-physics)
    - [1.9 Latent & Visual Features (39 (+3))](#substrate-latent-visual-features)
    - [1.10 Prompt-Only Implicit Probes (5)](#substrate-prompt-only-implicit-probes)
  - [**2. Coupling Topologies (Axis II)**](#2-coupling-topologies-axis-ii) *(full view: [by_coupling.md](docs/by_coupling.md))*
  - [**3. Agent Consumption Roles (Axis III)**](#3-agent-consumption-roles-axis-iii) *(full view: [by_consumption.md](docs/by_consumption.md))*
  - [**4. Interactive World Domains**](#4-interactive-world-domains) *(full view: [by_domain.md](docs/by_domain.md))*
  - [**5. Evaluation & Benchmarks** (72)](#5-evaluation-and-benchmarks)
  - [**6. Related Surveys**](#6-related-surveys)
- [**Data, Analysis & Multi-Axis Views**](#data-analysis-and-multi-axis-views)
- [**Contributing & Auto-Update**](#contributing-and-auto-update)
- [**Star History**](#star-history)

---

# Latest Papers

All **460 full-text audited papers** (+ **9 auto-pending** pinned at top in muted gray) sorted chronologically (newest first by `YYYY.MM`). Verified papers follow by year with recent entries expanded by default.

<a id="auto-pending"></a>

## Auto-Triaged — Pending Full-Text Review (9 papers)

> Automatically staged by Paper Radar (abstract triage) and rendered in muted gray at the top of every list until maintainers complete full-text PDF verification.

1. `[arXiv 2026.12]` $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{Action-Risk Halting: Predicting What}}$ $\color{#656d76}{\textsf{Matters: Calibrated Action Risk}}$ $\color{#656d76}{\textsf{for Accepting Latent Forecasts}}$ $\color{#656d76}{\textsf{in Dynamic Robot Manipulation}}$ [[paper]](https://arxiv.org/abs/2612.38688)
2. `[arXiv 2026.12]` $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{WorldRUA: Zero-Shot Robot-Use Agents}}$ $\color{#656d76}{\textsf{with a Built-in World}}$ $\color{#656d76}{\textsf{Model}}$ [[paper]](https://arxiv.org/abs/2612.38306)
3. `[arXiv 2026.12]` $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{Lean World Model: Formal}}$ $\color{#656d76}{\textsf{Theorem Proving with Lean}}$ $\color{#656d76}{\textsf{World Models}}$ [[paper]](https://arxiv.org/abs/2612.34760)
4. `[arXiv 2026.12]` $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{Rehearsal: Scalable World Model-Based}}$ $\color{#656d76}{\textsf{Reinforcement Learning for Embodied}}$ $\color{#656d76}{\textsf{Intelligence}}$ [[paper]](https://arxiv.org/abs/2612.34257)
5. `[arXiv 2026.12]` $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{UniPLM: Unified Physical Language}}$ $\color{#656d76}{\textsf{Model for Autonomous Driving}}$ [[paper]](https://arxiv.org/abs/2612.28074)
6. `[arXiv 2026.12]` $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{HWM-0 Technical Report: Scaling}}$ $\color{#656d76}{\textsf{Robot Learning through Unified}}$ $\color{#656d76}{\textsf{World Modeling}}$ [[paper]](https://arxiv.org/abs/2612.24933)
7. `[arXiv 2026.12]` $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{Cosmos-Latent-Policy: Video Foundation Model}}$ $\color{#656d76}{\textsf{is Action Policy Learner}}$ $\color{#656d76}{\textsf{in Latent Space}}$ [[paper]](https://arxiv.org/abs/2612.23913)
8. `[arXiv 2026.12]` $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{RoboPRM: Knowing How Far}}$ $\color{#656d76}{\textsf{Is Not Knowing Which}}$ $\color{#656d76}{\textsf{Way: Robotics Progress Ranking}}$ $\color{#656d76}{\textsf{Model for Test-Time Steering}}$ [[paper]](https://arxiv.org/abs/2612.23627)
9. `[2026.12, Preprint 2026]` $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{A Declared World as}}$ $\color{#656d76}{\textsf{a Guard for Self-Driving:}}$ $\color{#656d76}{\textsf{Language-Model Decisions at Junctions}}$ $\color{#656d76}{\textsf{Whose Signal Cannot Be}}$ $\color{#656d76}{\textsf{Read}}$ [[paper]](https://doi.org/10.20944/preprints202612.1600.v1)

<a id="year-2026"></a>

## Year 2026 (323 papers)

1. `[2026.12, NeurIPS 2026 Workshop]` **EES**: From Manuals to Worlds: Synthesizing Executable Enterprise Environments for LLM Agents [[paper]](https://arxiv.org/abs/2612.23819)
2. `[arXiv 2026.12]` **FleetAlign**: Aligning Embodied Multi-Agent Systems against Compounding Gray Failure [[paper]](https://arxiv.org/abs/2612.23083)
3. `[arXiv 2026.12]` **4DCodeArena**: Benchmarking Coding Agents for Executable 4D World Modeling [[paper]](https://arxiv.org/abs/2612.22564)
4. `[arXiv 2026.12]` **CoMind**: A world-modelling account of long-term theory of mind in humans and machines [[paper]](https://arxiv.org/abs/2612.22006)
5. `[arXiv 2026.12]` **WORLDEDIT**: Agents Edit the Weights, a Differentiable World Model Checks and Refines Them [[paper]](https://arxiv.org/abs/2612.21440)
6. `[arXiv 2026.12]` **Closure**: Treating Reasoning as a Cost in Open-World Agentic Planning [[paper]](https://arxiv.org/abs/2612.20708)
7. `[arXiv 2026.12]` **Bri4Dge**: Bridging Agent Reasoning with World Model Prediction through 4D Point Steering [[paper]](https://arxiv.org/abs/2612.19475)
8. `[arXiv 2026.12]` **Robotic Reward-R1**: RL-Based Reward Model Training for World-Model-Driven VLA Policy [[paper]](https://arxiv.org/abs/2612.19314)
9. `[arXiv 2026.12]` **VTA**: Visual Thought Action Model: Grounding Video Foundation Models for Generalizable Robot Manipulation [[paper]](https://arxiv.org/abs/2612.19032)
10. `[arXiv 2026.12]` **CoWISE**: Jointly Training LLM Agents and World Models to Express and Use World Information [[paper]](https://arxiv.org/abs/2612.18226)
11. `[arXiv 2026.12]` **DASHWORLD**: Benchmarking Visual World Modeling on Dashboards [[paper]](https://arxiv.org/abs/2612.17885)
12. `[arXiv 2026.12]` **DriveVerse**: Agentic Driving World Modeling for Generation, Simulation and Evaluation [[paper]](https://arxiv.org/abs/2612.17071)
13. `[arXiv 2026.12]` **EquationsNotNetworks**: Equations, Not Networks: LLM-Written Robot Models for Data-Efficient Control from One Video [[paper]](https://arxiv.org/abs/2612.16265)
14. `[arXiv 2026.12]` **BodyHarness**: An Efficient Path Toward General-Purpose Humanoid Autonomy [[paper]](https://arxiv.org/abs/2612.16041)
15. `[arXiv 2026.12]` **PLAR**: Look Ahead, Speak Once: Latent Reasoning Distilled from Privileged Solver Plans for Long-Horizon Visual Puzzles [[paper]](https://arxiv.org/abs/2612.15943)
16. `[arXiv 2026.12]` **Steer-S1**: Scaling World-Action Models via Steerability Pretraining [[paper]](https://arxiv.org/abs/2612.15277)
17. `[arXiv 2026.12]` **HarnessWorld**: Learning to Look Ahead for Efficient Recursive Self-Improvement of Agent Harnesses [[paper]](https://arxiv.org/abs/2612.15249)
18. `[arXiv 2026.12]` **OSCP**: Ordered State-Change Prediction for Reinforcement Learning of Agents [[paper]](https://arxiv.org/abs/2612.13675)
19. `[arXiv 2026.12]` **AgentBlackBox**: Learning Counterfactual World Models for Debugging and Repairing Language Agents [[paper]](https://arxiv.org/abs/2612.13437)
20. `[arXiv 2026.12]` **WorldAA**: A Unified Framework for World Model Evaluation and Capability Analysis [[paper]](https://arxiv.org/abs/2612.13258)
21. `[arXiv 2026.12]` **GraphGit**: A Robotic Manipulation System with Scene-Graph Memory and Checkable World Modeling [[paper]](https://arxiv.org/abs/2612.13192)
22. `[arXiv 2026.12]` **WebLinker**: State-Transition Graph Guided Trajectory Synthesis for Autonomous Web Agents [[paper]](https://arxiv.org/abs/2612.13085)
23. `[arXiv 2026.12]` **HS-CVR**: Test-Time Scaling with World Models for Spatial Reasoning [[paper]](https://arxiv.org/abs/2612.13006)
24. `[arXiv 2026.12]` **The Idea Gap**: Why Open LLM Agents Fail New Environments [[paper]](https://arxiv.org/abs/2612.08999)
25. `[arXiv 2026.12]` **MedLean**: A Modest Step Toward Reviving Formal Medical Verification as a Safety World Model in the Era of MLLMs [[paper]](https://arxiv.org/abs/2612.06157)
26. `[arXiv 2026.12]` **PreVision**: Predict the Product, Not the Observation: Product-Level World Models for Coding Agents [[paper]](https://arxiv.org/abs/2612.04946)
27. `[arXiv 2026.12]` From World Dynamics to Task Progress: Task-State World Models for Embodied Decision-Making [[paper]](https://arxiv.org/abs/2612.03548)
28. `[arXiv 2026.12]` **CONMAN**: Steering LLM Agent Actions via Contrastive World Model Manipulation [[paper]](https://arxiv.org/abs/2612.03051)
29. `[arXiv 2026.12]` **WASD**: Writing Agents Steer Dreams [[paper]](https://arxiv.org/abs/2612.02446)
30. `[2026.12, NeurIPS 2026]` **Social-JEPA / LID-Bench**: Imagine, Don't Narrate: The Generative Bottleneck in World Models of Interaction Dynamics [[paper]](https://arxiv.org/abs/2612.01242)
31. `[arXiv 2026.12]` **FaB-Fly**: Foresight and Backtracking for Aerial Vision-and-Language Navigation [[paper]](https://arxiv.org/abs/2612.01211)
32. `[arXiv 2026.12]` **World Decision Model**: Decision-Aware World Modeling for Reliable Long-Horizon Agents [[paper]](https://arxiv.org/abs/2612.00802)
33. `[arXiv 2026.11]` **RoMA**: VLM as Universal Robot Policy via Environment Scaling [[paper]](https://arxiv.org/abs/2611.41797)
34. `[arXiv 2026.11]` **WMem**: Learning to Remember by Modeling Memory Dynamics with World Models [[paper]](https://arxiv.org/abs/2611.41270)
35. `[arXiv 2026.11]` **ForeSay**: Reading World-Model Predictions with Language [[paper]](https://arxiv.org/abs/2611.41120)
36. `[arXiv 2026.11]` Four Logged Interactions for Control of New Shapes: A Frozen Vision-Language Model Meets Latent World Models [[paper]](https://arxiv.org/abs/2611.41017)
37. `[arXiv 2026.11]` **AWAM-0**: Agentic World Action Model for Embodied Intelligence [[paper]](https://arxiv.org/abs/2611.39553)
38. `[arXiv 2026.11]` **PAN 2**: Joint Conceptual and Perceptual Modeling Enables World Simulation and Simulative Reasoning [[paper]](https://arxiv.org/abs/2611.38268)
39. `[arXiv 2026.11]` **Advantage-Change Querying**: Which World-Model Errors Matter for Training Language Agents? [[paper]](https://arxiv.org/abs/2611.36982)
40. `[arXiv 2026.11]` **PlaySmith**: From Watching to Playing: Auto-Playing Video Games with a Self-Constructed Code World Model [[paper]](https://arxiv.org/abs/2611.35702)
41. `[arXiv 2026.11]` Do We Still Need Reinforcement Learning When We Can Read the World Model? [[paper]](https://arxiv.org/abs/2611.34656)
42. `[arXiv 2026.11]` Economic World Model [[paper]](https://arxiv.org/abs/2611.32663)
43. `[arXiv 2026.11]` **ActField**: Learning Action Effects as Continuous-Time Latent Dynamics [[paper]](https://arxiv.org/abs/2611.30659)
44. `[2026.11, NeurIPS 2026]` Seeing Together, Acting Apart: Shared Environmental Understanding for Multi-Robot Navigation [[paper]](https://arxiv.org/abs/2611.30310)
45. `[arXiv 2026.11]` **Persuasion from Within**: Model-Based Insider Attacks in Multi-Agent LLM Debate and Consensus [[paper]](https://arxiv.org/abs/2611.28660)
46. `[arXiv 2026.11]` Beyond Future Views: Exploring Future-State World Models for Vision-Language Navigation [[paper]](https://arxiv.org/abs/2611.27418)
47. `[arXiv 2026.11]` **Verify2Act**: Critic-Guided Latent World Models for Verifying Language-Conditioned Manipulation Plans [[paper]](https://arxiv.org/abs/2611.25243)
48. `[arXiv 2026.11]` Think Once, Act Fast: Cost-Effective Recursive Self-Improvement for Decision Model Harness [[paper]](https://arxiv.org/abs/2611.22432)
49. `[arXiv 2026.11]` Macro Control and Capability Evaluation of Black-Box World Models: A Two-Regime Framework for LLM-Agent Markets [[paper]](https://arxiv.org/abs/2611.19311)
50. `[arXiv 2026.11]` Large language models as oncology world models [[paper]](https://arxiv.org/abs/2611.18994)
51. `[arXiv 2026.11]` **POSG-Eval**: Evaluating LLM-Generated World Models for Neuro-Symbolic Reasoning [[paper]](https://arxiv.org/abs/2611.14419)
52. `[arXiv 2026.11]` **ShopMind**: A Mental World Model for Personalized and Realistic E-Commerce User Simulation [[paper]](https://arxiv.org/abs/2611.11897)
53. `[arXiv 2026.11]` **WorldMind**: Test-Time Scaling for Visual Spatial Reasoning Through Latent World Simulation [[paper]](https://arxiv.org/abs/2611.10151)
54. `[arXiv 2026.11]` Toward the Era of Agentic Embodied Intelligence [[paper]](https://arxiv.org/abs/2611.09124)
55. `[arXiv 2026.11]` **MKD2World**: A Typed Spatial Markdown World Model for Web Agents [[paper]](https://arxiv.org/abs/2611.06544)
56. `[arXiv 2026.11]` **Jev with Foresight**: Safe Language-Guided Autonomous Driving via a Language World Model [[paper]](https://arxiv.org/abs/2611.05448)
57. `[arXiv 2026.11]` **RAG-PJ**: Computer-Use Agents Gain Little Benefit from a World Model When Conditioned on Tutorials [[paper]](https://arxiv.org/abs/2611.04073)
58. `[arXiv 2026.11]` Can You Predict the Next Mind in the Symphony? Toward Multi-Turn Multi-Party Mental World Modeling [[paper]](https://arxiv.org/abs/2611.02988)
59. `[arXiv 2026.11]` **Predictive Guardrails Audit**: Predictive Safety Guardrails Do Not Always Make LLM Agents Safer [[paper]](https://arxiv.org/abs/2611.02815)
60. `[2026.11, IEEE ICTAI 2026]` Creating Hybrid Interactive Narrative Systems with LLM: From Formal Description to Evaluation [[paper]](https://arxiv.org/abs/2611.02807)
61. `[arXiv 2026.11]` **RUBRICWORLD**: World Model-Guided Rubric Optimization for LLM Graders [[paper]](https://arxiv.org/abs/2611.01986)
62. `[2026.11, NeurIPS 2026]` **SCOUT**: Planning under Occlusion via Object-Centric World Model Rollouts [[paper]](https://arxiv.org/abs/2611.01600)
63. `[arXiv 2026.11]` **WorldSketch**: Sketching World Models for Zero-Shot Mobile Manipulation [[paper]](https://arxiv.org/abs/2611.00513)

<details>
<summary><strong>View earlier 260 papers from 2026 (2026–2026.10)</strong></summary>

64. `[arXiv 2026.10]` **AWM (Read-Grounded)**: Agentic World Modeling for Agent Test-Time Scaling without Environment Replica [[paper]](https://arxiv.org/abs/2610.40927)
65. `[arXiv 2026.10]` Vision-Language Agents Can Learn in Their Own Latent Worlds [[paper]](https://arxiv.org/abs/2610.36925)
66. `[arXiv 2026.10]` How Humans Learn Unfamiliar Worlds: A Think-Aloud Dataset on ARC-AGI-3 [[paper]](https://arxiv.org/abs/2610.34523)
67. `[2026.10, NeurIPS 2026]` **Social-WM-EvalGap**: The Social World Model Evaluation Gap [[paper]](https://arxiv.org/abs/2610.33014)
68. `[arXiv 2026.10]` Anticipating Social Consequences with Distributional World Models [[paper]](https://arxiv.org/abs/2610.30657)
69. `[arXiv 2026.10]` From Single-Actor Environments to Multi-Actor Event Worlds: Can LLMs Be Event World Models? [[paper]](https://arxiv.org/abs/2610.30488)
70. `[arXiv 2026.10]` Agentic World Action Models [[paper]](https://arxiv.org/abs/2610.30136)
71. `[arXiv 2026.10]` Steering Black-Box Large Language Model Agents with Pitfall Anticipation World Model [[paper]](https://arxiv.org/abs/2610.29139)
72. `[arXiv 2026.10]` Self-Improving Agents with World Model Predictive Paths [[paper]](https://arxiv.org/abs/2610.28945)
73. `[arXiv 2026.10]` **LAMB**: Latent Multi-Hypothesis Beliefs for Long-Horizon Large Language Agents [[paper]](https://arxiv.org/abs/2610.26955)
74. `[arXiv 2026.10]` **Agima**: Train An Imaginative Agent [[paper]](https://arxiv.org/abs/2610.26845)
75. `[2026.10, NeurIPS 2026]` **EmbodiedWorld-200K**: Toward Embodied World Agents via Embodied-Planning Dataset and Interactive World Models [[paper]](https://arxiv.org/abs/2610.25959)
76. `[2026.10, Findings EMNLP 2026]` **TESS**: LLM-guided Translation, Exploration, Simulation, and Search for Embodied Task Planning [[paper]](https://arxiv.org/abs/2610.25930)
77. `[2026.10, NeurIPS 2026]` From Views to Worlds: Active Exploration over 3D Worlds for Vision-Language Models [[paper]](https://arxiv.org/abs/2610.24676)
78. `[2026.10, NeurIPS 2026]` Axiomatic World Modeling for Physics Reasoning [[paper]](https://arxiv.org/abs/2610.24519)
79. `[arXiv 2026.10]` Beyond Next-Screen Prediction: The Decision Value of GUI World Models [[paper]](https://arxiv.org/abs/2610.24372)
80. `[arXiv 2026.10]` Language Models Learn to Improve Language Models [[paper]](https://arxiv.org/abs/2610.23344)
81. `[arXiv 2026.10]` **LAW**: Unifying Language, Action, and World Modeling for Agentic Physical Intelligence [[paper]](https://arxiv.org/abs/2610.23334)
82. `[arXiv 2026.10]` **GlobeBench**: Evaluating Text-Based World Model Capabilities for Scalable Environment Simulations [[paper]](https://arxiv.org/abs/2610.22708)
83. `[arXiv 2026.10]` **OntoAct**: Hypothesis-Based Neuro-Symbolic Agents through Ontological Abstraction [[paper]](https://arxiv.org/abs/2610.21983)
84. `[arXiv 2026.10]` **CoWorld Reasoner**: Agentic Multimodal Reasoning with the Evolving Video World Model-Driven Harness [[paper]](https://arxiv.org/abs/2610.21910)
85. `[arXiv 2026.10]` Look Before You Restore: Learning to Predict Before Acting for Agentic Image Restoration [[paper]](https://arxiv.org/abs/2610.20384)
86. `[arXiv 2026.10]` **Model What Matters**: Decision-Guided Selective World Modeling for Language Agents [[paper]](https://arxiv.org/abs/2610.19642)
87. `[arXiv 2026.10]` Write Once, Plan Many: Building Reusable Visual Planning Systems from One Scene [[paper]](https://arxiv.org/abs/2610.19234)
88. `[arXiv 2026.10]` Failure Recovery via Belief Updates and World Modeling for Long-Horizon Agents [[paper]](https://arxiv.org/abs/2610.18082)
89. `[arXiv 2026.10]` **CivWorldBench**: Evaluating Language World Models in Structured Multi-Agent Sandbox Worlds [[paper]](https://arxiv.org/abs/2610.16450)
90. `[arXiv 2026.10]` **ANTE**: Anticipate, Then Execute -- Learning Internal World Models for Coding Agents from Verified Beliefs [[paper]](https://arxiv.org/abs/2610.15368)
91. `[arXiv 2026.10]` **ObsSpec**: Accelerating Agentic Reinforcement Learning with Observation Speculation [[paper]](https://arxiv.org/abs/2610.15246)
92. `[arXiv 2026.10]` **ExeWorldBench**: Benchmarking Code-Based Executable 3D World Modeling [[paper]](https://arxiv.org/abs/2610.15166)
93. `[arXiv 2026.10]` Latent World Action Model for GUI Agents [[paper]](https://arxiv.org/abs/2610.14228)
94. `[arXiv 2026.10]` Predict Before You Modify: Learning Improvement Dynamics for Self-Evolving Agents [[paper]](https://arxiv.org/abs/2610.13991)
95. `[arXiv 2026.10]` Training User Simulators with Latent Intrinsic Feedback [[paper]](https://arxiv.org/abs/2610.13617)
96. `[arXiv 2026.10]` **JANUS**: Enhancing Long-Horizon Autonomous Research with Co-Evolving World Models [[paper]](https://arxiv.org/abs/2610.13194)
97. `[arXiv 2026.10]` **RoleWorld**: Knowledge Transfer in World Modeling with Functional Role Abstractions [[paper]](https://arxiv.org/abs/2610.13172)
98. `[arXiv 2026.10]` **EvoBelief**: Falsifiable World Models for Self-Improving LLM Agents [[paper]](https://arxiv.org/abs/2610.12789)
99. `[arXiv 2026.10]` Language Models as AI Research World Models [[paper]](https://arxiv.org/abs/2610.12235)
100. `[arXiv 2026.10]` Right Screen, Wrong Transition: World Models as Verifiers for GUI Agents [[paper]](https://arxiv.org/abs/2610.11942)
101. `[arXiv 2026.10]` **MEMENTO 3**: Model-Based Recursive Self-Improvement through Reflective Rulebooks [[paper]](https://arxiv.org/abs/2610.11794)
102. `[arXiv 2026.10]` Safe, Persistent, and Evolving Agent Harness for Understanding Partially Observable Worlds [[paper]](https://arxiv.org/abs/2610.11552)
103. `[arXiv 2026.10]` Environmental Feedback Modeling Matters: Rethinking Feedback Treatment in Agentic Hindsight Self-Distillation [[paper]](https://arxiv.org/abs/2610.11384)
104. `[arXiv 2026.10]` **LLM-IDEA**: Identifiability-Driven Experimental Agent for Autonomous Discovery of Mechanistic World Models [[paper]](https://arxiv.org/abs/2610.11253)
105. `[arXiv 2026.10]` **MemoWM**: How World Models Change What Agents Need to Remember [[paper]](https://arxiv.org/abs/2610.10778)
106. `[arXiv 2026.10]` **MIMESIS**: Learning User Simulators as Training Environments for Interactive Agents [[paper]](https://arxiv.org/abs/2610.09484)
107. `[arXiv 2026.10]` **AdvSim2Real**: Training Web Agents Against Adaptive Prompt Injection in a Web World Model [[paper]](https://arxiv.org/abs/2610.08773)
108. `[arXiv 2026.10]` **WorldSolver**: Can LLM Agents Simulate the Physical Dynamics via Solver Generation? [[paper]](https://arxiv.org/abs/2610.08720)
109. `[arXiv 2026.10]` **latent-SR**: Long-Horizon Textual World Modeling through Structured Reasoning [[paper]](https://arxiv.org/abs/2610.06637)
110. `[arXiv 2026.10]` From Traces to Agentic Worlds: Agentic Language World Models for Interactive Environment Simulation [[paper]](https://arxiv.org/abs/2610.06100)
111. `[arXiv 2026.10]` **Imagine to Act**: High-Fidelity Data Synthesis via Image Editing World Model for Scalable GUI Agent Training [[paper]](https://arxiv.org/abs/2610.05861)
112. `[arXiv 2026.10]` **Software World Models**: From Consequence Prediction to Decision Value [[paper]](https://arxiv.org/abs/2610.04940)
113. `[arXiv 2026.10]` **CURIO**: Curiosity-Driven Test-Time Learning for Open-Ended Discovery [[paper]](https://arxiv.org/abs/2610.04851)
114. `[arXiv 2026.10]` **Video2World**: Benchmarking Coding Agents for Interactive World Modeling from Embodied Videos [[paper]](https://arxiv.org/abs/2610.04432)
115. `[arXiv 2026.10]` **PB-GRPO**: Learning Socially Adaptive LLM Agents from Persona-Driven Simulation with Preference-Batched GRPO [[paper]](https://arxiv.org/abs/2610.04132)
116. `[2026.10, NeurIPS 2026]` **ReFract**: Benchmarking Perspective Awareness in Language Model Agents with Text World Models [[paper]](https://arxiv.org/abs/2610.03356)
117. `[2026.10, Findings EMNLP 2026]` **EpiWorld**: Grounding LLM Policy Agents in Epidemiological World Models [[paper]](https://arxiv.org/abs/2610.02744)
118. `[arXiv 2026.10]` **Ego2World**: Compiling Egocentric Cooking Videos into Executable Worlds for Belief-State Planning [[paper]](https://arxiv.org/abs/2610.02715)
119. `[arXiv 2026.10]` How To Train Your World Model: Fine-tuning vs RAG for LM-based World Modeling [[paper]](https://arxiv.org/abs/2610.02542)
120. `[arXiv 2026.10]` **Mimir**: Physics-Grounded LLM Agents for Long-Horizon Irrigation Control [[paper]](https://arxiv.org/abs/2610.02038)
121. `[arXiv 2026.10]` **AutoGUIWorld**: Image Generators as Visual World Models for GUI Agent [[paper]](https://arxiv.org/abs/2610.01215)
122. `[2026.10, NeurIPS 2026]` **Kepler**: Auditable World Models for ARC-AGI-3 [[paper]](https://arxiv.org/abs/2610.00834)
123. `[arXiv 2026.10]` When Do Causal World Models Help Modular LLM Agents [[paper]](https://arxiv.org/abs/2610.00012)
124. `[arXiv 2026.10]` Heavy-Tailed Memory Traces in Long-Horizon Language Agents [[paper]](https://arxiv.org/abs/2610.00010)
125. `[arXiv 2026.09]` **Schema**: Discovering Unknown Environments via Agentic Program Induction [[paper]](https://arxiv.org/abs/2609.39140)
126. `[arXiv 2026.09]` **Asking the World**: Generalist Physical Reasoning through Agentic World Modeling and Probing [[paper]](https://arxiv.org/abs/2609.39135)
127. `[2026.09, NeurIPS 2026]` Beyond Prediction: Steering VLM Agents with Retrospective World Modeling [[paper]](https://arxiv.org/abs/2609.39101)
128. `[arXiv 2026.09]` **EVOKE**: Eliciting World Knowledge in Agents for Transferable Decision-Making [[paper]](https://arxiv.org/abs/2609.38334)
129. `[arXiv 2026.09]` **PrecogUI**: Proactive GUI Agents via Pre-cognitive Simulation and Experience Retrieval [[paper]](https://arxiv.org/abs/2609.36923)
130. `[arXiv 2026.09]` **DEEPREWIND**: Predicting and Repairing Premature Commitments in Deep Research Agents [[paper]](https://arxiv.org/abs/2609.36344)
131. `[2026.09, ACM ICMR 2026]` **Lookahead-R**: Budget-Aware Tool Retrieval via Execution-Centric Planning [[paper]](https://arxiv.org/abs/2609.35811)
132. `[arXiv 2026.09]` Before Acting, Change the State: Prospective State Intervention for Web Agents under Deceptive Interfaces [[paper]](https://arxiv.org/abs/2609.34974)
133. `[arXiv 2026.09]` Proactive Dialogue Policy Optimization via Cognitive-State Transition [[paper]](https://arxiv.org/abs/2609.34948)
134. `[arXiv 2026.09]` **CompoWorld**: Compositional Environment Scaling for General Agents [[paper]](https://arxiv.org/abs/2609.33665)
135. `[arXiv 2026.09]` Does Learning to Predict the World Help Agents Act? Auditing World-Model PostTraining [[paper]](https://arxiv.org/abs/2609.33335)
136. `[arXiv 2026.09]` **World Agent**: Can Language Models Keep a World Running? [[paper]](https://arxiv.org/abs/2609.32692)
137. `[arXiv 2026.09]` The GUI Is Not the State: Diagnosing State Aliasing in GUI World Models [[paper]](https://arxiv.org/abs/2609.32679)
138. `[arXiv 2026.09]` **COUNTERMEM**: World-Model Verified Counter-Factual Memory for Language Agents [[paper]](https://arxiv.org/abs/2609.31874)
139. `[arXiv 2026.09]` **Agent-Editing World Model**: Rethinking World Modeling for LLM Agents [[paper]](https://arxiv.org/abs/2609.28416)
140. `[arXiv 2026.09]` World State Generator [[paper]](https://arxiv.org/abs/2609.24744)
141. `[arXiv 2026.09]` Few-Shot Demonstrations Elicit the Use of In-Context World Representations in LLMs [[paper]](https://arxiv.org/abs/2609.24352)
142. `[arXiv 2026.09]` **GAVEL**: Graph World Models for Verified and Efficient Long-Horizon LLM Task Planning [[paper]](https://arxiv.org/abs/2609.19315)
143. `[arXiv 2026.09]` **World Model Science**: Self-Organized Criticality, Weak Chaos, and Metastable Belief Dynamics in Long-Horizon LLM Agents [[paper]](https://arxiv.org/abs/2609.17419)
144. `[arXiv 2026.09]` Token Efficient Task Execution via Application Behavior Modeling for Web Agents [[paper]](https://arxiv.org/abs/2609.13491)
145. `[arXiv 2026.09]` **Belief-State Engine**: Augmenting LLMs for Principled Planning Under Partial Observability [[paper]](https://arxiv.org/abs/2609.10036)
146. `[arXiv 2026.09]` World-Time Compute with Verified Code World Models [[paper]](https://arxiv.org/abs/2609.09163)
147. `[arXiv 2026.09]` **VeriScene**: Reconstructing Crime Scenes from Legal Evidence via World-Model Agent [[paper]](https://arxiv.org/abs/2609.08342)
148. `[arXiv 2026.09]` **VeriPhy**: Agentic Physical Reasoning for World Model Evaluation and Refinement [[paper]](https://arxiv.org/abs/2609.03153)
149. `[2026.09, Findings EMNLP 2026]` **Discriminative WM**: Discriminative World Models for Web Agents [[paper]](https://arxiv.org/abs/2609.02885)
150. `[arXiv 2026.09]` Belief-Calibrated Optimization: An Explicit World Model for Agentic Optimization [[paper]](https://arxiv.org/abs/2609.01861)
151. `[arXiv 2026.09]` **WMLLM**: Self-Evolving Optimization Agents via Predict-Then-Act World Modeling [[paper]](https://arxiv.org/abs/2609.01608)
152. `[arXiv 2026.09]` **StudentSim**: Training LLM-based Student Simulators [[paper]](https://arxiv.org/abs/2609.01591)
153. `[2026.09, EMNLP 2026]` World Model-Guided Reinforcement Learning via Counterfactual User Engagement Simulation [[paper]](https://arxiv.org/abs/2609.01067)
154. `[arXiv 2026.09]` **BB-WM**: Towards a belief-based world model for LLM agents [[paper]](https://arxiv.org/abs/2609.00455)
155. `[2026.09, Findings EMNLP 2026]` **GUI-CC**: Benchmarking Contextual Consistency of GUI World Models as Agent Environments [[paper]](https://arxiv.org/abs/2609.00048)
156. `[arXiv 2026.09]` **HyperWorld**: Hypergraph-Structured State Serialization Improves Learned Textual World Models [[paper]](https://arxiv.org/abs/2609.00002)
157. `[2026.08, EMNLP 2026]` **WebWorld**: The Browser as a World Model for Self-Improving Web Code [[paper]](https://arxiv.org/abs/2608.30530)
158. `[2026.08, EMNLP 2026]` **WM-Policy SVD**: How do World Models and Policies Compose in LLM Agents? A Joint Spectral and Behavioral Account [[paper]](https://arxiv.org/abs/2608.30067)
159. `[arXiv 2026.08]` An Enclosed Mode Is a Gauge Choice: Topology Relative to Reach in Certified Code World Models [[paper]](https://arxiv.org/abs/2608.28541)
160. `[arXiv 2026.08]` **Code as Worlds**: Agentic Discovery of Executable World Representations for Physical Reasoning [[paper]](https://arxiv.org/abs/2608.27549)
161. `[arXiv 2026.08]` **WM-R1**: Training GUI Agents to Reason and leverage World Models with Reinforcement Learning [[paper]](https://arxiv.org/abs/2608.27508)
162. `[2026.08, IEEE RO-MAN 2026]` **STEP**: State-Aware Task Estimation and Planning with Multi-Modal LLMs for Human-Robot Collaboration [[paper]](https://arxiv.org/abs/2608.27225)
163. `[arXiv 2026.08]` Agentic Game Development as a Verifiable Trajectory Data Engine for Scaling World Models [[paper]](https://arxiv.org/abs/2608.25518)
164. `[arXiv 2026.08]` **ParallelWorld**: Test-Time Scaling for Agentic Embodied Reasoning [[paper]](https://arxiv.org/abs/2608.22971)
165. `[2026.08, IROS 2026]` World-Model-Grounded LLM Planning for AUV and ASV Navigation Near Offshore Wind Farms [[paper]](https://arxiv.org/abs/2608.19661)
166. `[arXiv 2026.08]` **GAPL**: Grounded Action-effect Policy Learning for LLM-Based Trajectory Planning [[paper]](https://arxiv.org/abs/2608.18254)
167. `[arXiv 2026.08]` An Omitted Mode Is a Rare Rule: The Sampling-Verification Danger Law in Continuous Code World Models [[paper]](https://arxiv.org/abs/2608.17956)
168. `[arXiv 2026.08]` When Stories Evolve: Benchmarking LLM Storytelling Across Agent Architectures in Open-Ended World Simulations [[paper]](https://arxiv.org/abs/2608.15654)
169. `[2026.08, AAAI 2027]` **Twin**: Playing an Unknown Game with a Test-Time Digital Twin [[paper]](https://arxiv.org/abs/2608.14490)
170. `[arXiv 2026.08]` Scaling Automatic Research Agents via World Models [[paper]](https://arxiv.org/abs/2608.12564)
171. `[arXiv 2026.08]` **AutoWorldModel-Bench**: A State-Centric Benchmark for Automated World-Model Research [[paper]](https://arxiv.org/abs/2608.11216)
172. `[arXiv 2026.08]` **Model Discovery Agent**: LLM-assisted Bayesian experiment design for data-efficient discovery of mechanistic world models [[paper]](https://arxiv.org/abs/2608.09696)
173. `[2026.08, EMNLP 2026]` **MemWM**: Memory-Augmented Text-Based World Model [[paper]](https://arxiv.org/abs/2608.07107)
174. `[arXiv 2026.08]` **EnvACE**: Internalizing Environment Dynamics via World Rehearsal for Agentic Reinforcement Learning [[paper]](https://arxiv.org/abs/2608.06197)
175. `[arXiv 2026.08]` **AppDeltaWorld**: Transition-Grounded Delta Code World Model for Mobile GUI Agents [[paper]](https://arxiv.org/abs/2608.05891)
176. `[arXiv 2026.08]` **DreamGuard**: Efficient Runtime Guardrail for LLM Agents via Risk-Aware World Model [[paper]](https://arxiv.org/abs/2608.05695)
177. `[arXiv 2026.08]` **PhysMind**: From Video to Executable Worlds for Training-Free Physical Reasoning [[paper]](https://arxiv.org/abs/2608.04575)
178. `[arXiv 2026.08]` Structured LLM Reasoning for Zero-Shot Human--Robot Coordination Under Hidden Goals [[paper]](https://arxiv.org/abs/2608.04309)
179. `[2026.08, ESORICS 2026]` Agentic Incident Response through Digital Twin-Enhanced Multiscale Planning [[paper]](https://arxiv.org/abs/2608.02422)
180. `[arXiv 2026.08]` **FedWorld**: Scope-Aware Federation of Agent World Models [[paper]](https://arxiv.org/abs/2608.01561)
181. `[arXiv 2026.07]` **NeSyFS**: A Neuro-symbolic Fast-Slow Thinking Framework for LLM Agent under Partial Observability [[paper]](https://arxiv.org/abs/2607.28942)
182. `[arXiv 2026.07]` Learning Stateful Predictive Knowledge From Experience [[paper]](https://arxiv.org/abs/2607.28638)
183. `[arXiv 2026.07]` **Tycho**: Active Abstraction with Programmatic World Models for ARC-AGI-3 [[paper]](https://arxiv.org/abs/2607.28287)
184. `[arXiv 2026.07]` **TAPO**: Transition-Aware Policy Optimization for LLM Agents [[paper]](https://arxiv.org/abs/2607.27973)
185. `[arXiv 2026.07]` Mental World Modeling [[paper]](https://arxiv.org/abs/2607.27201)
186. `[arXiv 2026.07]` The Physics of Multi-Turn Long-Horizon Planning: From Pre-training to Post-training via Single- and Multi-Teacher On-Policy Agentic Distillation [[paper]](https://arxiv.org/abs/2607.24720)
187. `[arXiv 2026.07]` **STP**: Scaling GUI Agents with Visual State Transitions [[paper]](https://arxiv.org/abs/2607.24112)
188. `[2026.07, CROS 2026]` **Embodied GPT-5.1**: Evidence of a World Model? [[paper]](https://arxiv.org/abs/2607.23899)
189. `[2026.07, ACM AISec 2026]` **False Prophets**: On the Security of World Models in Agentic Systems [[paper]](https://arxiv.org/abs/2607.23147)
190. `[arXiv 2026.07]` **Agentic Real2Sim**: Physics-based World Modeling with Vision-Language Agents [[paper]](https://arxiv.org/abs/2607.19190)
191. `[2026.07, Findings EMNLP 2026]` **EvolvingWorld**: An Open-Schema Framework for Co-Evolving Role-Play Agents and World Model in Interactive Literary World [[paper]](https://arxiv.org/abs/2607.17250)
192. `[arXiv 2026.07]` Reward-Driven LLM Agent Workflows: Synthesizing POMDP Routing and Self-Correction for Autonomous Decision-Making [[paper]](https://arxiv.org/abs/2607.17038)
193. `[arXiv 2026.07]` **Simulate to Generalize**: Scaling Stateful Supervision for API-calling Agents using LLM World Models [[paper]](https://arxiv.org/abs/2607.16900)
194. `[arXiv 2026.07]` Reflective Agentic Physics Control for Physically Plausible Video Generation [[paper]](https://arxiv.org/abs/2607.16355)
195. `[2026.07, NeurIPS 2026]` Masked Diffusion Language Models are Strong and Steerable Text-Based World Models for Agentic RL [[paper]](https://arxiv.org/abs/2607.16204)
196. `[arXiv 2026.07]` **DSWorld**: A Data Science World Model for Efficient Autonomous Agents [[paper]](https://arxiv.org/abs/2607.15901)
197. `[arXiv 2026.07]` **ToolVerse**: Unlocking Massive Environments and Long-Horizon Tasks for Agentic Reinforcement Learning [[paper]](https://arxiv.org/abs/2607.15660)
198. `[2026.07, ACM MM 2026]` **SeerGuard**: A Safety Framework for Mobile GUI Agents via World Model Prediction [[paper]](https://arxiv.org/abs/2607.15550)
199. `[arXiv 2026.07]` Do Coding Agents Need Executable World Models, Simplification, and Verification to Solve ARC-AGI-3? [[paper]](https://arxiv.org/abs/2607.15439)
200. `[arXiv 2026.07]` **Play-Adequacy**: When a Verified World Model Still Loses: Play-Adequacy vs Prediction-Accuracy in LLM-Synthesized Code World Models [[paper]](https://arxiv.org/abs/2607.14169)
201. `[arXiv 2026.07]` Measuring Harness-Induced Belief Divergence in Multi-Step LLM Agents [[paper]](https://arxiv.org/abs/2607.04528)
202. `[arXiv 2026.07]` Object-Centric Environment Modeling for Agentic Tasks [[paper]](https://arxiv.org/abs/2607.02846)
203. `[arXiv 2026.07]` Repair the Amplifier, Not the Symptom: Stable World-Model Correction for Agent Rollouts [[paper]](https://arxiv.org/abs/2607.01767)
204. `[2026.07, IEEE IAECST 2025]` **PASE**: Safe and Adaptive Cloud Healing: Verifying LLM-Generated Recovery Plans with a Neural-Symbolic World Model [[paper]](https://arxiv.org/abs/2607.01595)
205. `[arXiv 2026.07]` **OPINE-World**: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3 [[paper]](https://arxiv.org/abs/2607.01531)
206. `[arXiv 2026.06]` Ask the World Before Acting: Environment Probing for Calibrated Agent World Models [[paper]](https://arxiv.org/abs/2606.31422)
207. `[2026.06, Findings EMNLP 2026]` **WorldEvolver**: Self-Evolving World Models for LLM Agent Planning [[paper]](https://arxiv.org/abs/2606.30639)
208. `[arXiv 2026.06]` **FutureNav**: Unified World-Action Modeling for Vision-and-Language Navigation [[paper]](https://arxiv.org/abs/2606.30367)
209. `[arXiv 2026.06]` **LWDrive**: Layer-Wise World-Model-Guided Vision-Language Model Planning for Autonomous Driving [[paper]](https://arxiv.org/abs/2606.29879)
210. `[arXiv 2026.06]` Cognitive World Model for Progressive BDI/E Trajectory Evaluation of Conversational Agents [[paper]](https://arxiv.org/abs/2606.29495)
211. `[arXiv 2026.06]` Agent vs. Parametric World Models: Hybrid Planning for Reliable Language Agents [[paper]](https://arxiv.org/abs/2606.27806)
212. `[arXiv 2026.06]` Textual Belief States for World Models: Identifiable Representation Learning Under Strict Mediation [[paper]](https://arxiv.org/abs/2606.27681)
213. `[2026.06, EMNLP 2026]` **Internalizing the Future**: A Unified Agentic Training Paradigm for World Model Planning [[paper]](https://arxiv.org/abs/2606.27483)
214. `[arXiv 2026.06]` Towards Evaluation of Implicit Software World Models in Coding LLMs [[paper]](https://arxiv.org/abs/2606.27406)
215. `[2026.06, EMNLP 2026]` **AAWM**: Beyond Next-Observation Prediction: Agent-Authored World Modeling for Sequential Decision Making [[paper]](https://arxiv.org/abs/2606.25421)
216. `[arXiv 2026.06]` **Qwen-AgentWorld**: Language World Models for General Agents [[paper]](https://arxiv.org/abs/2606.24597)
217. `[arXiv 2026.06]` Social World Model for Lifelong Social Intelligence [[paper]](https://arxiv.org/abs/2606.21315)
218. `[arXiv 2026.06]` **EnvRL**: Learn from Environment Dynamics in Agentic Reinforcement Learning [[paper]](https://arxiv.org/abs/2606.17680)
219. `[arXiv 2026.06]` Model Validation of Agentic AI Systems: A POMDP-Based Framework for Belief-State, Forecast, and Policy Validation [[paper]](https://arxiv.org/abs/2606.17383)
220. `[arXiv 2026.06]` Can Agents Infer Environment from Interaction? Evidence from Agentic Automata Learning [[paper]](https://arxiv.org/abs/2606.16576)
221. `[arXiv 2026.06]` **Mind-Studio**: Executable World Models with Lookahead Evaluation for Partially Observable Games [[paper]](https://arxiv.org/abs/2606.16070)
222. `[2026.06, COLM 2026]` **SIMMER**: Benchmarking Latent Failures in LLM Executable Planning with a World Model [[paper]](https://arxiv.org/abs/2606.14574)
223. `[arXiv 2026.06]` **ProPlay**: Procedural World Models for Self-Evolving LLM Agents [[paper]](https://arxiv.org/abs/2606.12780)
224. `[arXiv 2026.06]` **ReflectiChain**: Epistemic Grounding in LLM-Driven World Models for Supply Chain Resilience [[paper]](https://arxiv.org/abs/2606.10359)
225. `[arXiv 2026.06]` **Sim2Schedule**: A Simulator-Guided LLM Framework for Autonomous Open-Pit Mine Scheduling [[paper]](https://arxiv.org/abs/2606.10286)
226. `[arXiv 2026.06]` Learning Explicit Behavioral Models with Adaptive Questions and World-Model Probes [[paper]](https://arxiv.org/abs/2606.07127)
227. `[2026.06, NeurIPS 2026]` **Astra-WM**: Thinking with Imagination: Agentic Visual Spatial Reasoning with World Simulators [[paper]](https://arxiv.org/abs/2606.06476)
228. `[2026.06, NeurIPS 2026]` Autoregressive Diffusion World Models for Off-Policy Evaluation of LLM Agents [[paper]](https://arxiv.org/abs/2606.05558)
229. `[arXiv 2026.06]` **MIRAGE**: Mobile Agents with Implicit Reasoning and Generative World Models [[paper]](https://arxiv.org/abs/2606.04627)
230. `[arXiv 2026.06]` **Simulate, Reason, Decide**: Scientific Reasoning with LLMs for Simulation-Driven Decision Making [[paper]](https://arxiv.org/abs/2606.04505)
231. `[arXiv 2026.06]` **WM-Recovery**: A Close Look At World Model Recovery In Supervised Fine-Tuned LLM Planners [[paper]](https://arxiv.org/abs/2606.03685)
232. `[arXiv 2026.06]` **See, Foresee, Act**: Intent-Aware World Modeling for Proactive Retail Assistance [[paper]](https://arxiv.org/abs/2606.03371)
233. `[2026.06, EMNLP 2026]` **PaW**: Policy and World Modeling Co-Training for Language Agents [[paper]](https://arxiv.org/abs/2606.02388)
234. `[2026.06, EMNLP 2026]` **COMAP**: Co-Evolving World Models and Agent Policies for LLM Agents [[paper]](https://arxiv.org/abs/2606.02372)
235. `[2026.06, ACM SIGKDD 2026]` Scaling Agentic Capabilities via Grounded Interaction Synthesis [[paper]](https://arxiv.org/abs/2606.02001)
236. `[2026.06, ACL 2026]` **SafeMCP**: Proactive Power Regulation for LLM Agent Defense via Environment-Grounded Look-Ahead Reasoning [[paper]](https://arxiv.org/abs/2606.01991)
237. `[2026.06, medRxiv 2026]` **MedGenesis**: Toward a World Model for Autonomous Clinical and Translational Research [[paper]](https://doi.org/10.64898/2026.06.14.26355612)
238. `[arXiv 2026.05]` **PatchWorld**: Gradient-Free Optimization of Executable World Models for Agent Environments [[paper]](https://arxiv.org/abs/2605.30880)
239. `[arXiv 2026.05]` From Static Context to Calibrated Interactive RL: Mitigating Distribution Shift in Multi-turn Dialogue with Aligned Simulator [[paper]](https://arxiv.org/abs/2605.26403)
240. `[2026.05, Findings EMNLP 2026]` **VeriTrace**: Evolving Mental Models for Deep Research Agents [[paper]](https://arxiv.org/abs/2605.26081)
241. `[arXiv 2026.05]` Know You Before You Speak: User-State Modeling for LLM Personalization in Multi-Turn Conversation [[paper]](https://arxiv.org/abs/2605.24647)
242. `[2026.05, NeurIPS 2026]` **ECHO**: Terminal Agents Learn World Models for Free [[paper]](https://arxiv.org/abs/2605.24517)
243. `[2026.05, IEEE ITSC 2026]` **Reason--Imagine--Act**: Closed-Loop LLM Decision Making with World Models for Autonomous Driving [[paper]](https://arxiv.org/abs/2605.24004)
244. `[arXiv 2026.05]` Efficient Agentic Reasoning Through Self-Regulated Simulative Planning [[paper]](https://arxiv.org/abs/2605.22138)
245. `[arXiv 2026.05]` **OSCToM**: RL-Guided Adversarial Generation for High-Order Theory of Mind [[paper]](https://arxiv.org/abs/2605.20423)
246. `[arXiv 2026.05]` Rewarding Beliefs, Not Actions: Consistency-Guided Credit Assignment for Long-Horizon Agents [[paper]](https://arxiv.org/abs/2605.20061)
247. `[2026.05, NeurIPS 2026]` **Baba in Wonderland**: Online Self-Supervised Dynamics Discovery for Executable World Models [[paper]](https://arxiv.org/abs/2605.16725)
248. `[arXiv 2026.05]` Agentifying Patient Dynamics within LLMs through Interacting with Clinical World Model [[paper]](https://arxiv.org/abs/2605.14723)
249. `[2026.05, NeurIPS 2026]` Learning POMDP World Models from Observations with Language-Model Priors [[paper]](https://arxiv.org/abs/2605.13740)
250. `[2026.05, SIGDIAL 2026]` Embodied Multi-Agent Coordination by Aligning World Models Through Dialogue [[paper]](https://arxiv.org/abs/2605.12920)
251. `[arXiv 2026.05]` How Mobile World Model Guides GUI Agents? [[paper]](https://arxiv.org/abs/2605.10347)
252. `[arXiv 2026.05]` **MCP-Cosmos**: World Model-Augmented Agents for Complex Task Execution in MCP Environments [[paper]](https://arxiv.org/abs/2605.09131)
253. `[arXiv 2026.05]` **EnvSimBench**: A Benchmark for Evaluating and Improving LLM-Based Environment Simulation [[paper]](https://arxiv.org/abs/2605.07247)
254. `[arXiv 2026.05]` The Context Gathering Decision Process: A POMDP Framework for Agentic Search [[paper]](https://arxiv.org/abs/2605.07042)
255. `[2026.05, Artificial General Intelligence 2026]` Executable World Models for ARC-AGI-3 in the Era of Coding Agents [[paper]](https://arxiv.org/abs/2605.05138)
256. `[arXiv 2026.05]` Distilling Bayesian Belief States into Language Models for Auditable Negotiation [[paper]](https://arxiv.org/abs/2605.04507)
257. `[2026.04, ACM MM 2026]` **WorldVLM**: Distilling World Model Imagination into VLMs for Dynamic Spatial Reasoning [[paper]](https://arxiv.org/abs/2604.26934)
258. `[2026.04, Lecture Notes in Networks and Systems 2026]` **AGEL-Comp**: A Neuro-Symbolic Framework for Compositional Generalization in Interactive Agents [[paper]](https://arxiv.org/abs/2604.26522)
259. `[2026.04, COLM 2026]` Learning Reasoning World Models for Parallel Code [[paper]](https://arxiv.org/abs/2604.20926)
260. `[2026.04, ACL 2026]` **TriEx**: A Game-based Tri-View Framework for Explaining Internal Reasoning in Multi-Agent LLMs [[paper]](https://arxiv.org/abs/2604.20043)
261. `[arXiv 2026.04]` **Agent-World**: Scaling Real-World Environment Synthesis for Evolving General Agent Intelligence [[paper]](https://arxiv.org/abs/2604.18292)
262. `[arXiv 2026.04]` **Aether**: Network Validation Using Agentic AI and Digital Twin [[paper]](https://arxiv.org/abs/2604.18233)
263. `[arXiv 2026.04]` Training LLM Agents for Spontaneous, Reward-Free Self-Evolution via World Knowledge Exploration [[paper]](https://arxiv.org/abs/2604.18131)
264. `[2026.04, Findings ACL 2026]` **Seeing Isn't Believing**: Mitigating Belief Inertia via Active Intervention in Embodied Agents [[paper]](https://arxiv.org/abs/2604.17252)
265. `[2026.04, EMNLP 2026]` Beyond State Consistency: Behavior Consistency in Text-Based World Models [[paper]](https://arxiv.org/abs/2604.13824)
266. `[arXiv 2026.04]` From Topology to Trajectory: LLM-Driven World Models for Supply Chain Resilience [[paper]](https://arxiv.org/abs/2604.11041)
267. `[arXiv 2026.04]` Do LLMs Build Spatial World Models? Evidence from Grid-World Maze Tasks [[paper]](https://arxiv.org/abs/2604.10690)
268. `[arXiv 2026.04]` **WorldMAP**: Bootstrapping Vision-Language Navigation Trajectory Prediction with Generative World Models [[paper]](https://arxiv.org/abs/2604.07957)
269. `[arXiv 2026.04]` Coupling Macro Dynamics and Micro States for Long-Horizon Social Simulation [[paper]](https://arxiv.org/abs/2604.05516)
270. `[arXiv 2026.04]` **Readable Minds**: Emergent Theory-of-Mind-Like Behavior in LLM Poker Agents [[paper]](https://arxiv.org/abs/2604.04157)
271. `[arXiv 2026.04]` User Simulator-Guided Multi-Turn Preference Optimization for Reasoning LLM-based Conversational Recommendation [[paper]](https://arxiv.org/abs/2604.03671)
272. `[2026.04, Findings EMNLP 2026]` **UI-Oceanus**: Scaling GUI Agents with Synthetic Environmental Dynamics [[paper]](https://arxiv.org/abs/2604.02345)
273. `[2026.03, ECCV 2026]` **Describe-Then-Act**: Proactive Agent Steering via Distilled Language-Action World Models [[paper]](https://arxiv.org/abs/2603.23149)
274. `[arXiv 2026.03]` **Mind over Space**: Can Multimodal Large Language Models Mentally Navigate? [[paper]](https://arxiv.org/abs/2603.21577)
275. `[arXiv 2026.03]` **DreamPlan**: Efficient Reinforcement Fine-Tuning of Vision-Language Planners via Video World Models [[paper]](https://arxiv.org/abs/2603.16860)
276. `[2026.03, AAAI 2026]` Adaptive Theory of Mind for LLM-based Multi-Agent Coordination [[paper]](https://arxiv.org/abs/2603.16264)
277. `[arXiv 2026.03]` Dynamic Theory of Mind as a Temporal Memory Problem: Evidence from Large Language Models [[paper]](https://arxiv.org/abs/2603.14646)
278. `[arXiv 2026.03]` **ICPRL**: Acquiring Physical Intuition from Interactive Control [[paper]](https://arxiv.org/abs/2603.13295)
279. `[arXiv 2026.03]` Towards a Neural Debugger for Python [[paper]](https://arxiv.org/abs/2603.09951)
280. `[arXiv 2026.03]` Reward Prediction with Factorized World States [[paper]](https://arxiv.org/abs/2603.09400)
281. `[arXiv 2026.03]` Agentic LLM Planning via Step-Wise PDDL Simulation: An Empirical Characterisation [[paper]](https://arxiv.org/abs/2603.06064)
282. `[arXiv 2026.03]` Specification-Driven Generation and Evaluation of Discrete-Event World Models via the DEVS Formalism [[paper]](https://arxiv.org/abs/2603.03784)
283. `[arXiv 2026.02]` Code World Models for Parameter Control in Evolutionary Algorithms [[paper]](https://arxiv.org/abs/2602.22260)
284. `[arXiv 2026.02]` **ActionEngine**: From Reactive to Programmatic Web Agents via State Machine Memory [[paper]](https://arxiv.org/abs/2602.20502)
285. `[2026.02, ICML 2026]` Scaling Inference-Time Computation via Opponent Simulation: Enabling Online Strategic Adaptation in Repeated Negotiation [[paper]](https://arxiv.org/abs/2602.19309)
286. `[arXiv 2026.02]` **K-Search**: LLM Kernel Generation via Co-Evolving Intrinsic World Model [[paper]](https://arxiv.org/abs/2602.19128)
287. `[arXiv 2026.02]` Computer-using world model [[paper]](https://arxiv.org/abs/2602.17365)
288. `[arXiv 2026.02]` **VLM-DEWM**: Dynamic External World Model for Verifiable and Resilient Vision-Language Planning in Manufacturing [[paper]](https://arxiv.org/abs/2602.15549)
289. `[arXiv 2026.02]` World-Model Augmented Web Agents with Action Correction [[paper]](https://arxiv.org/abs/2602.15384)
290. `[2026.02, EMNLP 2026]` World Models for Policy Refinement in StarCraft II [[paper]](https://arxiv.org/abs/2602.14857)
291. `[2026.02, ICML 2026]` **WebWorld**: A Large-Scale World Model for Web Agent Training [[paper]](https://arxiv.org/abs/2602.14721)
292. `[arXiv 2026.02]` Budget-Constrained Agentic Large Language Models: Intention-Based Planning for Costly Tool Use [[paper]](https://arxiv.org/abs/2602.11541)
293. `[2026.02, COLM 2026]` Neuro-Symbolic Synergy for World Modeling [[paper]](https://arxiv.org/abs/2602.10480)
294. `[arXiv 2026.02]` Affordances Enable Partial World Modeling with LLMs [[paper]](https://arxiv.org/abs/2602.10390)
295. `[2026.02, ICML 2026]` **AWM (Infinity)**: Agent World Model: Infinity Synthetic Environments for Agentic Reinforcement Learning [[paper]](https://arxiv.org/abs/2602.10090)
296. `[2026.02, NeurIPS 2026]` **Code2World**: A GUI World Model via Renderable Code Generation [[paper]](https://arxiv.org/abs/2602.09856)
297. `[arXiv 2026.02]` Debugging code world models [[paper]](https://arxiv.org/abs/2602.07672)
298. `[2026.02, ICLR 2026]` **Theory of Space**: Can Foundation Models Construct Spatial Beliefs through Active Exploration? [[paper]](https://arxiv.org/abs/2602.07055)
299. `[2026.02, ICLR 2026]` Codified Finite-state Machines for Role-playing [[paper]](https://arxiv.org/abs/2602.05905)
300. `[2026.02, NeurIPS 2026]` Reinforcement World Model Learning for LLM-based Agents [[paper]](https://arxiv.org/abs/2602.05842)
301. `[2026.02, Findings EMNLP 2026]` **SWE-World**: Building Software Engineering Agents in Docker-Free Environments [[paper]](https://arxiv.org/abs/2602.03419)
302. `[arXiv 2026.02]` **SafePred**: A Predictive Guardrail for Computer-Using Agents via World Models [[paper]](https://arxiv.org/abs/2602.01725)
303. `[2026.02, NeurIPS 2026]` **ARTIS**: Agentic Risk-Aware Test-Time Scaling via Iterative Simulation [[paper]](https://arxiv.org/abs/2602.01709)
304. `[2026.02, ICML 2026]` Generative Visual Code Mobile World Models [[paper]](https://arxiv.org/abs/2602.01576)
305. `[arXiv 2026.02]` Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents [[paper]](https://arxiv.org/abs/2602.00929)
306. `[2026.01, ICLR 2026]` Test-Time Mixture of World Models for Embodied Agents in Dynamic Environments [[paper]](https://arxiv.org/abs/2601.22647)
307. `[2026.01, EMNLP 2026]` **DynaWeb**: Model-Based Reinforcement Learning of Web Agents [[paper]](https://arxiv.org/abs/2601.22149)
308. `[arXiv 2026.01]` **World of Workflows**: A Benchmark for Bringing World Models to Enterprise Systems [[paper]](https://arxiv.org/abs/2601.22130)
309. `[2026.01, ICML 2026]` **PathWise**: Planning through World Model for Automated Heuristic Design via Self-Evolving LLMs [[paper]](https://arxiv.org/abs/2601.20539)
310. `[arXiv 2026.01]` **CASSANDRA**: Programmatic and Probabilistic Learning and Inference for Stochastic World Modeling [[paper]](https://arxiv.org/abs/2601.18620)
311. `[2026.01, Findings EMNLP 2026]` Aligning Agentic World Models via Knowledgeable Experience Learning [[paper]](https://arxiv.org/abs/2601.13247)
312. `[arXiv 2026.01]` What Do LLM Agents Know About Their World? Task2Quiz: A Paradigm for Studying Environment Understanding [[paper]](https://arxiv.org/abs/2601.09503)
313. `[2026.01, Findings EMNLP 2026]` **MACRO-LLM**: LLM-Empowered Multi-Agent Collaborative Reasoning under Spatiotemporal Partial Observability [[paper]](https://arxiv.org/abs/2601.09295)
314. `[2026.01, ACL 2026]` **FOREAGENT**: Can We Predict Before Executing Machine Learning Agents? [[paper]](https://arxiv.org/abs/2601.05930)
315. `[2026.01, Findings EMNLP 2026]` **MobileDreamer**: Generative Sketch World Model for GUI Agent [[paper]](https://arxiv.org/abs/2601.04035)
316. `[2026.01, ACL 2026]` **WM-Tool Audit**: Current Agents Fail to Leverage World Model as Tool for Foresight [[paper]](https://arxiv.org/abs/2601.03905)
317. `[2026.01, ACL 2026]` **AlignUSER**: Human-Aligned LLM Agents via World Models for Recommender System Evaluation [[paper]](https://arxiv.org/abs/2601.00930)
318. `[2026, ACL 2026]` **Word-to-World**: From Word to World: Can Large Language Models be Implicit Text-based World Models? [[paper]](https://arxiv.org/abs/2512.18832)
319. `[2026, AAMAS 2026]` **MENSA**: Leveraging Mental Simulation for In-Context Policy Improvement in LLM Agents [[paper]](https://doi.org/10.65109/bbrh3447)
320. `[2026, MLNLPM 2026]` **NovaWM**: An Action-Conditioned World Model for State Simulation in StarCraft II [[paper]](https://doi.org/10.1145/3832928.3832995)
321. `[2026, IEEE RO-MAN 2026]` **PRISM**: Planning with Belief under Incomplete World Models [[paper]](https://doi.org/10.1109/ro-man72286.2026.11714809)
322. `[2026, Research Square 2026]` The World Is a Hypothesis: Epistemic Control for Executable World-Model Agents in Novel Interactive Environments [[paper]](https://doi.org/10.21203/rs.3.rs-10462949/v1)
323. `[2026, AAMAS 2026]` Towards Foresighted AI Cooperators with LLM-driven Decision-Time Planning [[paper]](https://doi.org/10.65109/xalp4331)

</details>

<a id="year-2025"></a>

## Year 2025 (87 papers)

1. `[2025.12, CVPR 2026]` **Align While Search**: Belief-Guided Exploratory Inference for World-Grounded Embodied Agents [[paper]](https://arxiv.org/abs/2512.24461)
2. `[2025.12, AAAI 2026]` **SPIRAL**: Symbolic LLM Planning via Grounded and Reflective Search [[paper]](https://arxiv.org/abs/2512.23167)
3. `[2025.12, NeurIPS 2026]` **Agent2World**: Learning to Generate Symbolic World Models via Adaptive Multi-Agent Feedback [[paper]](https://arxiv.org/abs/2512.22336)
4. `[2025.12, CVPR 2026]` Active Intelligence in Video Avatars via Closed-loop World Modeling [[paper]](https://arxiv.org/abs/2512.20615)
5. `[2025.12, EMNLP 2025]` **MobileWorldBench**: Towards Semantic World Modeling For Mobile Agents [[paper]](https://arxiv.org/abs/2512.14014)
6. `[2025.12, SIGGRAPH Asia 2026]` **VDAWorld**: World Modelling via VLM-Directed Abstraction and Simulation [[paper]](https://arxiv.org/abs/2512.11061)
7. `[2025.12, Findings CVPR 2026]` **SpatialDreamer**: Incentivizing Spatial Reasoning via Active Mental Imagery [[paper]](https://arxiv.org/abs/2512.07733)
8. `[2025.12, COLM 2025]` Multilingual Agent-Based World Modeling for Social Science [[paper]](https://arxiv.org/abs/2512.07195)
9. `[2025.12, CVPR 2026]` **SIMPACT**: Simulation-Enabled Action Planning using Vision-Language Models [[paper]](https://arxiv.org/abs/2512.05955)
10. `[arXiv 2025.12]` Probing the effectiveness of World Models for Spatial Reasoning through Test-time Scaling [[paper]](https://arxiv.org/abs/2512.05809)

<details>
<summary><strong>View earlier 77 papers from 2025 (2025–2025.12)</strong></summary>

11. `[arXiv 2025.12]` **GTM**: Simulating the World of Tools for AI Agents [[paper]](https://arxiv.org/abs/2512.04535)
12. `[arXiv 2025.12]` **MindDrive**: An All-in-One Framework Bridging World Models and Vision-Language Model for End-to-End Autonomous Driving [[paper]](https://arxiv.org/abs/2512.04441)
13. `[2025.12, ICRA 2026]` LLM-Driven Corrective Robot Operation Code Generation with Static Text-Based Simulation [[paper]](https://arxiv.org/abs/2512.02002)
14. `[2025.12, CVPR 2026]` **NavForesee**: A Unified Vision-Language World Model for Hierarchical Planning and Dual-Horizon Navigation Prediction [[paper]](https://arxiv.org/abs/2512.01550)
15. `[arXiv 2025.11]` **Thinking by Doing**: Building Efficient World Model Reasoning in LLMs via Multi-turn Interaction [[paper]](https://arxiv.org/abs/2511.23476)
16. `[2025.11, AAAI 2026]` **UNeMo**: Collaborative Visual-Language Reasoning and Navigation via a Multimodal World Model [[paper]](https://arxiv.org/abs/2511.18845)
17. `[2025.11, EPiC Series in Technology 2025]` **Ask WhAI**: Probing Belief Formation in Role-Primed LLM Agents [[paper]](https://arxiv.org/abs/2511.14780)
18. `[2025.11, ICLR 2026]` Test-Time Adaptation for LLM Agents via Environment Interaction [[paper]](https://arxiv.org/abs/2511.04847)
19. `[2025.11, NeurIPS 2025]` **DR. WELL**: Dynamic Reasoning and Learning with Symbolic World Model for Embodied LLM-Based Multi-Agent Collaboration [[paper]](https://arxiv.org/abs/2511.04646)
20. `[2025.11, ICLR 2026]` **DreamGym**: Scaling Agent Learning via Experience Synthesis [[paper]](https://arxiv.org/abs/2511.03773)
21. `[arXiv 2025.11]` **Kosmos**: An AI Scientist for Autonomous Discovery [[paper]](https://arxiv.org/abs/2511.02824)
22. `[arXiv 2025.11]` Simulating Environments with Reasoning Models for Agent Training [[paper]](https://arxiv.org/abs/2511.01824)
23. `[arXiv 2025.10]` Evolving Interactive Diagnostic Agents in a Virtual Clinical Environment [[paper]](https://arxiv.org/abs/2510.24654)
24. `[arXiv 2025.10]` **WebATLAS**: An LLM Agent with Experience-Driven Memory and Action Simulation [[paper]](https://arxiv.org/abs/2510.22732)
25. `[2025.10, NeurIPS 2025]` **PhysVLM-AVR**: Active Visual Reasoning for Multimodal Large Language Models in Physical Environments [[paper]](https://arxiv.org/abs/2510.21111)
26. `[2025.10, NeurIPS 2025]` **PlanU**: Large Language Model Reasoning through Planning under Uncertainty [[paper]](https://arxiv.org/abs/2510.18442)
27. `[2025.10, ICLR 2026]` **World-in-World**: World Models in a Closed-Loop World [[paper]](https://arxiv.org/abs/2510.18135)
28. `[2025.10, NeurIPS 2025]` **VAGEN**: Reinforcing World Model Reasoning for Multi-Turn VLM Agents [[paper]](https://arxiv.org/abs/2510.16907)
29. `[2025.10, Findings EMNLP 2025]` Why Do LLM Agents Fail in Exploring New Environments? A World-Modeling Perspective [[paper]](https://arxiv.org/abs/2510.15047)
30. `[arXiv 2025.10]` **UI-Simulator**: LLMs as Scalable, General-Purpose Simulators For Evolving Digital Agent Training [[paper]](https://arxiv.org/abs/2510.14969)
31. `[2025.10, ICLR 2026]` **R-WoM**: Retrieval-augmented World Model For Computer-use Agents [[paper]](https://arxiv.org/abs/2510.11892)
32. `[2025.10, ICLR 2026]` **Dyna-Mind**: Learning to Simulate from Experience for Better AI Agents [[paper]](https://arxiv.org/abs/2510.09577)
33. `[2025.10, IEEE Trans. Pattern Anal. Mach. Intell. 2025]` **Dream to Recall**: Imagination-Guided Experience Retrieval for Memory-Persistent Vision-and-Language Navigation [[paper]](https://arxiv.org/abs/2510.08553)
34. `[arXiv 2025.10]` Active Confusion Expression in Large Language Models: Leveraging World Models toward Better Social Reasoning [[paper]](https://arxiv.org/abs/2510.07974)
35. `[arXiv 2025.10]` **CWM**: An Open-Weights LLM for Research on Code Generation with World Models [[paper]](https://arxiv.org/abs/2510.02387)
36. `[arXiv 2025.09]` Planning with Unified Multimodal Models [[paper]](https://arxiv.org/abs/2509.23014)
37. `[2025.09, Findings ACL 2026]` Infusing Theory of Mind into Socially Intelligent LLM Agents [[paper]](https://arxiv.org/abs/2509.22887)
38. `[arXiv 2025.09]` What-If Analysis of Large Language Models: Explore the Game World Using Proactive Thinking [[paper]](https://arxiv.org/abs/2509.04791)
39. `[2025.09, ICML 2025]` World Model Implanting for Test-time Adaptation of Embodied Agents [[paper]](https://arxiv.org/abs/2509.03956)
40. `[arXiv 2025.09]` Planning with Reasoning using Vision Language World Model [[paper]](https://arxiv.org/abs/2509.02722)
41. `[arXiv 2025.09]` Social World Models [[paper]](https://arxiv.org/abs/2509.00559)
42. `[arXiv 2025.08]` **SSRL**: Self-Search Reinforcement Learning [[paper]](https://arxiv.org/abs/2508.10874)
43. `[2025.08, IEEE Robot. Autom. Lett. 2025]` Imaginative World Modeling with Scene Graphs via VLM for Object Navigation [[paper]](https://arxiv.org/abs/2508.06990)
44. `[2025.08, ASE 2025]` **ProbGuard**: Proactive Runtime Monitoring for LLM Agent Safety via Probabilistic Prediction [[paper]](https://arxiv.org/abs/2508.00500)
45. `[arXiv 2025.07]` General Agentic Planning Through Simulative Reasoning with World Models [[paper]](https://arxiv.org/abs/2507.23773)
46. `[2025.07, EMNLP 2025]` CoEx Co-evolving World-model and Exploration [[paper]](https://arxiv.org/abs/2507.22281)
47. `[2025.07, NeurIPS 2025]` **MindJourney**: Test-Time Scaling with World Models for Spatial Reasoning [[paper]](https://arxiv.org/abs/2507.12508)
48. `[arXiv 2025.07]` **WebSynthesis**: World-Model-Guided MCTS for Efficient WebUI-Trajectory Synthesis [[paper]](https://arxiv.org/abs/2507.04370)
49. `[2025.06, ACL 2025]` Do Vision-Language Models Have Internal World Models? Towards an Atomic Evaluation [[paper]](https://arxiv.org/abs/2506.21876)
50. `[2025.06, ICRA 2026]` **PSALM-V**: Automating Symbolic Planning in Interactive Visual Environments with Large Language Models [[paper]](https://arxiv.org/abs/2506.20097)
51. `[2025.06, IEEE CASE 2025]` Adaptive Domain Modeling with Language Models: A Multi-Agent Approach to Task Planning [[paper]](https://arxiv.org/abs/2506.19592)
52. `[2025.06, NeurIPS 2025]` Wide-Horizon Thinking and Simulation-Based Evaluation for Real-World LLM Planning with Multifaceted Constraints [[paper]](https://arxiv.org/abs/2506.12421)
53. `[2025.06, AISTATS 2025]` Fact-Augmented Lookahead Planning for LLM Agents [[paper]](https://arxiv.org/abs/2506.09171)
54. `[2025.06, Conference on Reinforcement Learning... 2025]` **WorldLLM**: Improving LLMs' world modeling using curiosity-driven theory-making [[paper]](https://arxiv.org/abs/2506.06725)
55. `[arXiv 2025.06]` World Modelling Improves Language Model Agents [[paper]](https://arxiv.org/abs/2506.02918)
56. `[arXiv 2025.06]` **Dyna-Think**: Synergizing Reasoning, Acting, and World Model Simulation in AI Agents [[paper]](https://arxiv.org/abs/2506.00320)
57. `[arXiv 2025.05]` **ScreenExplorer**: Training a Vision Language Model for Diverse Exploration in Open GUI World [[paper]](https://arxiv.org/abs/2505.19095)
58. `[2025.05, Findings EMNLP 2025]` Unlocking Smarter Device Control: Foresighted Planning with a World Model-Driven Code Execution Approach [[paper]](https://arxiv.org/abs/2505.16422)
59. `[arXiv 2025.05]` Building a Stable Planner: An Extended Finite State Machine Based Planning Module for Mobile GUI Agent [[paper]](https://arxiv.org/abs/2505.14141)
60. `[arXiv 2025.05]` Learning Hierarchical Domain Models Through Environment-Grounded Interaction [[paper]](https://arxiv.org/abs/2505.13497)
61. `[arXiv 2025.05]` **LLM-BabyBench**: Can Language Models Plan in Worlds They Can Simulate? [[paper]](https://arxiv.org/abs/2505.12135)
62. `[2025.05, NeurIPS 2025]` **PoE-World**: Compositional World Modeling with Products of Programmatic Experts [[paper]](https://arxiv.org/abs/2505.10819)
63. `[2025.05, CoRL 2025]` **Imagine, Verify, Execute**: Memory-Guided Agentic Exploration with Vision-Language Models [[paper]](https://arxiv.org/abs/2505.07815)
64. `[2025.05, IEEE ETFA 2025]` Leveraging LLM Agents and Digital Twins for Fault Handling in Process Plants [[paper]](https://arxiv.org/abs/2505.02076)
65. `[2025.05, ACS 2025]` Deliberate Planning in Language Models with Symbolic Representation [[paper]](https://arxiv.org/abs/2505.01479)
66. `[2025.04, EMNLP 2025]` **WebEvolver**: Enhancing Web Agent Self-Improvement with Co-evolving World Model [[paper]](https://arxiv.org/abs/2504.21024)
67. `[2025.04, NeurIPS 2025]` **WALL-E 2.0**: World Alignment by NeuroSymbolic Learning improves World Model-based LLM Agents [[paper]](https://arxiv.org/abs/2504.15785)
68. `[2025.04, ICLR 2026]` **ViMo**: A Generative Visual GUI World Model for App Agents [[paper]](https://arxiv.org/abs/2504.13936)
69. `[2025.04, SIGIR 2025]` **Simulating Before Planning**: Constructing Intrinsic User World Model for User-Tailored Dialogue Policy Planning [[paper]](https://arxiv.org/abs/2504.13643)
70. `[arXiv 2025.04]` **SocioVerse**: A World Model for Social Simulation Powered by LLM Agents and A Pool of 10 Million Real-World Users [[paper]](https://arxiv.org/abs/2504.10157)
71. `[2025.04, NeurIPS 2025]` Enhancing Personalized Multi-Turn Dialogue with Curiosity Reward [[paper]](https://arxiv.org/abs/2504.03206)
72. `[arXiv 2025.03]` **Visualizing Thought**: Conceptual Diagrams Enable Robust Planning in LMMs [[paper]](https://arxiv.org/abs/2503.11790)
73. `[2025.03, ICLR 2025]` **SCOPE**: Broaden your SCOPE! Efficient Multi-turn Conversation Planning for LLMs with Semantic Space [[paper]](https://arxiv.org/abs/2503.11586)
74. `[2025.03, ACL 2025]` World Modeling Makes a Better Planner: Dual Preference Optimization for Embodied Task Planning [[paper]](https://arxiv.org/abs/2503.10480)
75. `[2025.03, NeurIPS 2025]` Language Models can Self-Improve at State-Value Estimation for Better Search [[paper]](https://arxiv.org/abs/2503.02878)
76. `[2025.03, IROS 2025]` **WMNav**: Integrating Vision-Language Models into World Models for Object Goal Navigation [[paper]](https://arxiv.org/abs/2503.02247)
77. `[2025.02, ACL 2025]` **TEXT2WORLD**: Benchmarking Large Language Models for Symbolic World Model Generation [[paper]](https://arxiv.org/abs/2502.13092)
78. `[arXiv 2025.02]` **EvolvingAgent**: Curriculum Self-evolving Agent with Continual World Model for Long-Horizon Tasks [[paper]](https://arxiv.org/abs/2502.05907)
79. `[2025.02, Findings NAACL 2025]` **CODESIM**: Multi-Agent Code Generation and Problem Solving through Simulation-Driven Planning and Debugging [[paper]](https://arxiv.org/abs/2502.05664)
80. `[2025.02, TMLR 2025]` Generating Symbolic World Models via Test-time Scaling of Large Language Models [[paper]](https://arxiv.org/abs/2502.04728)
81. `[arXiv 2025.01]` **ToM-agent**: Large Language Models as Theory of Mind Aware Generative Agents with Counterfactual Reflection [[paper]](https://arxiv.org/abs/2501.15355)
82. `[2025.01, Findings ACL 2026]` **RLHS**: Mitigating Misalignment in RLHF with Hindsight Simulation [[paper]](https://arxiv.org/abs/2501.08617)
83. `[2025, Nat. Commun. 2025]` A brain-inspired agentic architecture to improve planning with LLMs [[paper]](https://doi.org/10.1038/s41467-025-63804-5)
84. `[2025, IEEE ICPADS 2025]` **AndroidWMSearch**: Mobile Agents Tree Search With World Model [[paper]](https://doi.org/10.1109/icpads67057.2025.11323094)
85. `[2025, Findings EMNLP 2025]` Efficient Integration of External Knowledge to LLM-based World Models via Retrieval-Augmented Generation and Reinforcement Learning [[paper]](https://doi.org/10.18653/v1/2025.findings-emnlp.504)
86. `[2025, IEEE ISI 2025]` Empowering Multimodal Large Language Model as A Small Rule-Abiding World Simulator [[paper]](https://doi.org/10.1109/isi65680.2025.11201203)
87. `[2025, ICLR 2025]` **WMA**: Web Agents with World Models: Learning and Leveraging Environment Dynamics in Web Navigation [[paper]](https://arxiv.org/abs/2410.13232)

</details>

<a id="year-2024"></a>

## Year 2024 (37 papers)

1. `[2024.12, ICML 2025]` Mastering Board Games by External and Internal Planning with Language Models [[paper]](https://arxiv.org/abs/2412.12119)
2. `[2024.11, NeurIPS 2024]` **PIANIST**: Learning Partially Observable World Models with LLMs for Multi-Agent Decision Making [[paper]](https://arxiv.org/abs/2411.15998)
3. `[2024.11, ICLR 2025]` **GenEx**: Generating an Explorable World [[paper]](https://arxiv.org/abs/2411.11844)
4. `[2024.11, TMLR 2024]` LLM-Based World Models Can Make Decisions Solely, But Rigorous Evaluations are Needed [[paper]](https://arxiv.org/abs/2411.08794)
5. `[2024.11, AAAI 2025]` **Safe Planner**: Empowering Safety Awareness in Large Pre-Trained Models for Robot Task Planning [[paper]](https://arxiv.org/abs/2411.06920)
6. `[2024.11, TMLR 2025]` **WebDreamer**: Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents [[paper]](https://arxiv.org/abs/2411.06559)
7. `[2024.10, ICLR 2025]` **ADAM**: An Embodied Causal Agent in Open-World Environments [[paper]](https://arxiv.org/abs/2410.22194)
8. `[2024.10, SIGIR 2024]` Agentic Feedback Loop Modeling Improves Recommendation and User Simulation [[paper]](https://arxiv.org/abs/2410.20027)
9. `[2024.10, ICLR 2025]` Language Agents Meet Causality -- Bridging LLMs and Causal World Models [[paper]](https://arxiv.org/abs/2410.19923)
10. `[2024.10, ICRA 2025]` **CLIMB**: Language-Guided Continual Learning for Task Planning with Iterative Model Building [[paper]](https://arxiv.org/abs/2410.13756)

<details>
<summary><strong>View earlier 27 papers from 2024 (2024–2024.10)</strong></summary>

11. `[2024.10, Findings EMNLP 2024]` **DAVIS**: Planning Agent with Knowledge Graph-Powered Inner Monologue [[paper]](https://arxiv.org/abs/2410.09252)
12. `[arXiv 2024.10]` **WALL-E**: World Alignment by Rule Learning Improves World Model-based LLM Agents [[paper]](https://arxiv.org/abs/2410.07484)
13. `[2024.10, NeurIPS 2024]` **Embodied Agent Interface**: Benchmarking LLMs for Embodied Decision Making [[paper]](https://arxiv.org/abs/2410.07166)
14. `[2024.10, ACL 2024]` Deliberate Reasoning in Language Models as Structure-Aware Planning with an Accurate World Model [[paper]](https://arxiv.org/abs/2410.03136)
15. `[arXiv 2024.10]` Grounding Large Language Models In Embodied Environment With Imperfect World Models [[paper]](https://arxiv.org/abs/2410.02742)
16. `[2024.09, COLING 2024]` Making Large Language Models into World Models with Precondition and Effect Knowledge [[paper]](https://arxiv.org/abs/2409.12278)
17. `[2024.08, ICRA 2025]` **Points2Plans**: From Point Clouds to Long-Horizon Plans with Composable Relational Dynamics [[paper]](https://arxiv.org/abs/2408.14769)
18. `[2024.08, ICAPS 2024]` Automating Thought of Search: A Journey Towards Soundness and Completeness [[paper]](https://arxiv.org/abs/2408.11326)
19. `[2024.07, EMNLP 2024]` Enhancing Agent Learning through World Dynamics Modeling [[paper]](https://arxiv.org/abs/2407.17695)
20. `[2024.07, NeurIPS 2024]` Leveraging Environment Interaction for Automated PDDL Translation and Planning with Large Language Models [[paper]](https://arxiv.org/abs/2407.12979)
21. `[2024.07, RSS 2024]` **VLMPC**: Vision-Language Model Predictive Control for Robotic Manipulation [[paper]](https://arxiv.org/abs/2407.09829)
22. `[2024.07, ICLR 2025]` **Hypothetical Minds**: Scaffolding Theory of Mind for Multi-Agent Tasks with Large Language Models [[paper]](https://arxiv.org/abs/2407.07086)
23. `[arXiv 2024.06]` How Language Models Extrapolate Outside the Training Data: A Case Study in Textualized Gridworld [[paper]](https://arxiv.org/abs/2406.15275)
24. `[2024.06, ACM SIGKDD 2024]` **CityBench**: Evaluating the Capabilities of Large Language Models for Urban Tasks [[paper]](https://arxiv.org/abs/2406.13945)
25. `[2024.06, ACL 2024]` Can Language Models Serve as Text-Based World Simulators? [[paper]](https://arxiv.org/abs/2406.06485)
26. `[2024.06, NAACL 2025]` Language Models Can Infer Action Semantics for Symbolic Planners from Environment Feedback [[paper]](https://arxiv.org/abs/2406.02791)
27. `[arXiv 2024.06]` The Embodied World Model Based on LLM with Visual Information and Prediction-Oriented Prompts [[paper]](https://arxiv.org/abs/2406.00765)
28. `[2024.05, RSS 2024]` **InterPreT**: Interactive Predicate Learning from Language Feedback for Generalizable Task Planning [[paper]](https://arxiv.org/abs/2405.19758)
29. `[2024.04, ACM MM 2024]` **WorldGPT**: Empowering LLM as Multimodal World Model [[paper]](https://arxiv.org/abs/2404.18202)
30. `[arXiv 2024.03]` **MineDreamer**: Learning to Follow Instructions via Chain-of-Imagination for Simulated-World Control [[paper]](https://arxiv.org/abs/2403.12037)
31. `[2024.03, IEEE Trans. Pattern Anal. Mach. Intell. 2024]` **NavCoT**: Boosting LLM-Based Vision-and-Language Navigation via Learning Disentangled Reasoning [[paper]](https://arxiv.org/abs/2403.07376)
32. `[2024.02, CoRL 2024]` **RoboEXP**: Action-Conditioned Scene Graph via Interactive Exploration for Robotic Manipulation [[paper]](https://arxiv.org/abs/2402.15487)
33. `[2024.02, NeurIPS 2024]` **WorldCoder, a Model-Based LLM Agent**: Building World Models by Writing Code and Interacting with the Environment [[paper]](https://arxiv.org/abs/2402.12275)
34. `[2024.02, COLING 2025]` **PreAct**: Prediction Enhances Agent's Planning Ability [[paper]](https://arxiv.org/abs/2402.11534)
35. `[2024.02, RSS 2024]` Learning to Learn Faster from Human Feedback with Language Model Predictive Control [[paper]](https://arxiv.org/abs/2402.11450)
36. `[2024.02, ICML 2024]` **Position**: LLMs Can't Plan, But Can Help Planning in LLM-Modulo Frameworks [[paper]](https://arxiv.org/abs/2402.01817)
37. `[2024, NeurIPS 2024]` **Uncertainty of Thoughts**: Uncertainty-Aware Planning Enhances Information Seeking in Large Language Models [[paper]](https://doi.org/10.52202/079017-0762)

</details>

<a id="year-2023"></a>

## Year 2023 (13 papers)

1. `[arXiv 2023.11]` **LLM-State**: Open World State Representation for Long-horizon Task Planning with Large Language Model [[paper]](https://arxiv.org/abs/2311.17406)
2. `[2023.10, EMNLP 2023]` Theory of Mind for Multi-Agent Collaboration via Large Language Models [[paper]](https://arxiv.org/abs/2310.10701)
3. `[2023.10, ICLR 2024]` **VLP**: Video Language Planning [[paper]](https://arxiv.org/abs/2310.10625)
4. `[2023.10, Nat. Commun. 2023]` Improving Planning with Large Language Models: A Modular Agentic Architecture [[paper]](https://arxiv.org/abs/2310.00194)
5. `[2023.09, ICML 2024]` Reason for Future, Act for Now: A Principled Framework for Autonomous LLM Agents with Provable Sample Efficiency [[paper]](https://arxiv.org/abs/2309.17382)
6. `[2023.09, NeurIPS 2023]` Compositional Foundation Models for Hierarchical Planning [[paper]](https://arxiv.org/abs/2309.08587)
7. `[arXiv 2023.07]` **Tachikuma**: Understading Complex Interactions with Multi-Character and Novel Objects by Large Language Models [[paper]](https://arxiv.org/abs/2307.12573)
8. `[2023.06, ICRA 2023]` **Statler**: State-Maintaining Language Models for Embodied Reasoning [[paper]](https://arxiv.org/abs/2306.17840)
9. `[arXiv 2023.06]` Enhancing Common Ground Alignment and Negotiation through Theory of Mind Modeling [[paper]](https://arxiv.org/abs/2306.15253)
10. `[2023.05, EMNLP 2023]` **RAP**: Reasoning with Language Model is Planning with World Model [[paper]](https://arxiv.org/abs/2305.14992)
11. `[2023.05, NeurIPS 2023]` **LLM+PDDL**: Leveraging Pre-trained Large Language Models to Construct and Utilize World Models for Model-based Task Planning [[paper]](https://arxiv.org/abs/2305.14909)
12. `[2023.05, EMNLP 2023]` **ByteSized32**: A Corpus and Challenge Task for Generating Task-Specific World Models Expressed as Text Games [[paper]](https://arxiv.org/abs/2305.14879)
13. `[arXiv 2023.04]` Can Large Language Models Play Text Games Well? Current State-of-the-Art and Open Questions [[paper]](https://arxiv.org/abs/2304.02868)

---

# Papers by Category

Complete deduplicated taxonomy view ordered chronologically (newest `YYYY.MM` first within each category). For one-sentence paper summaries inside tables, use the dedicated sub-pages under `docs/` or the [Interactive Web Explorer](https://tongji-cac-lab.github.io/Awesome-World-Models-for-LLM-Agents/).

## 1. Representational Substrates (Axis I)

| # | Substrate Family | Papers | Trained<sup>&#42;</sup> | Peer-Reviewed | Jump |
| :---: | :--- | :---: | :---: | :---: | :---: |
| 1.1 | **Natural Language & DOM Observations** | 59 | 43 (73%) | 31 | [Browse](#substrate-natural-language-dom) |
| 1.2 | **Structured Text & Schemas** | 87 (+1) | 42 (48%) | 34 | [Browse](#substrate-structured-text-schemas) |
| 1.3 | **State Deltas** | 37 | 28 (76%) | 14 | [Browse](#substrate-state-deltas) |
| 1.4 | **Symbolic Graphs** | 62 | 12 (19%) | 29 | [Browse](#substrate-symbolic-graphs) |
| 1.5 | **Explicit Belief Carriers** | 55 | 20 (36%) | 23 | [Browse](#substrate-explicit-belief-carriers) |
| 1.6 | **Executable Code & PDDL** | 69 (+1) | 17 (25%) | 22 | [Browse](#substrate-executable-code-pddl) |
| 1.7 | **Pixel / Video Rollouts** | 33 (+3) | 19 (58%) | 10 | [Browse](#substrate-pixel-video-rollouts) |
| 1.8 | **3D / Active-View / Physics** | 14 (+1) | 7 (50%) | 7 | [Browse](#substrate-3d-active-view-physics) |
| 1.9 | **Latent & Visual Features** | 39 (+3) | 30 (77%) | 11 | [Browse](#substrate-latent-visual-features) |
| 1.10 | **Prompt-Only Implicit Probes** | 5 | 0 (0%) | 2 | [Browse](#substrate-prompt-only-implicit-probes) |

<sub><sup>&#42;</sup>Within-row share of papers training a world model and peer-reviewed counts strictly reflect the full-text audited core (`218 / 460 = 47.4%`); `(+k)` denotes auto-pending entries pinned at the top of that section.</sub>

<a id="substrate-natural-language-dom"></a>

### 1.1 Natural Language & DOM Observations (59)

*Open-ended next-state text and accessibility-tree rollouts leveraging pretrained LLM priors directly.*

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| **CONMAN**: Steering LLM Agent Actions via Contrastive World Model Manipulation | arXiv | 2026.12 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2612.03051) |
| Anticipating Social Consequences with Distributional World Models | arXiv | 2026.10 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2610.30657) |
| From Single-Actor Environments to Multi-Actor Event Worlds: Can LLMs Be Event World Models? | arXiv | 2026.10 | <kbd>Internalized</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.30488) |
| Self-Improving Agents with World Model Predictive Paths | arXiv | 2026.10 | <kbd>Shared Loop</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.28945) |
| Beyond Next-Screen Prediction: The Decision Value of GUI World Models | arXiv | 2026.10 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2610.24372) |
| **Model What Matters**: Decision-Guided Selective World Modeling for Language Agents | arXiv | 2026.10 | <kbd>Internalized</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.19642) |

<details>
<summary><strong>View earlier 53 papers in Natural Language & DOM Observations</strong> (59 papers)</summary>

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| **ObsSpec**: Accelerating Agentic Reinforcement Learning with Observation Speculation | arXiv | 2026.10 | <kbd>Co-Evolution</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2610.15246) |
| Environmental Feedback Modeling Matters: Rethinking Feedback Treatment in Agentic Hindsight Self-Distillation | arXiv | 2026.10 | <kbd>Internalized</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.11384) |
| **MemoWM**: How World Models Change What Agents Need to Remember | arXiv | 2026.10 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2610.10778) |
| **AdvSim2Real**: Training Web Agents Against Adaptive Prompt Injection in a Web World Model | arXiv | 2026.10 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2610.08773) |
| From Traces to Agentic Worlds: Agentic Language World Models for Interactive Environment Simulation | arXiv | 2026.10 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2610.06100) |
| **PB-GRPO**: Learning Socially Adaptive LLM Agents from Persona-Driven Simulation with Preference-Batched GRPO | arXiv | 2026.10 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2610.04132) |
| How To Train Your World Model: Fine-tuning vs RAG for LM-based World Modeling | arXiv | 2026.10 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.02542) |
| **Lookahead-R**: Budget-Aware Tool Retrieval via Execution-Centric Planning | ACM ICMR 2026 | 2026.09 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2609.35811) |
| Does Learning to Predict the World Help Agents Act? Auditing World-Model PostTraining | arXiv | 2026.09 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2609.33335) |
| World Model-Guided Reinforcement Learning via Counterfactual User Engagement Simulation | EMNLP 2026 | 2026.09 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2609.01067) |
| **WM-Policy SVD**: How do World Models and Policies Compose in LLM Agents? A Joint Spectral and Behavioral Account | EMNLP 2026 | 2026.08 | <kbd>Internalized</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2608.30067) |
| **AutoWorldModel-Bench**: A State-Centric Benchmark for Automated World-Model Research | arXiv | 2026.08 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2608.11216) |
| **EnvACE**: Internalizing Environment Dynamics via World Rehearsal for Agentic Reinforcement Learning | arXiv | 2026.08 | <kbd>Internalized</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2608.06197) |
| **TAPO**: Transition-Aware Policy Optimization for LLM Agents | arXiv | 2026.07 | <kbd>Internalized</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2607.27973) |
| **False Prophets**: On the Security of World Models in Agentic Systems | ACM AISec 2026 | 2026.07 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2607.23147) |
| Masked Diffusion Language Models are Strong and Steerable Text-Based World Models for Agentic RL | NeurIPS 2026 | 2026.07 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2607.16204) |
| **WorldEvolver**: Self-Evolving World Models for LLM Agent Planning | Findings EMNLP 2026 | 2026.06 | <kbd>Co-Evolution</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2606.30639) |
| **Qwen-AgentWorld**: Language World Models for General Agents | arXiv | 2026.06 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2606.24597) |
| **EnvRL**: Learn from Environment Dynamics in Agentic Reinforcement Learning | arXiv | 2026.06 | <kbd>Internalized</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2606.17680) |
| **Sim2Schedule**: A Simulator-Guided LLM Framework for Autonomous Open-Pit Mine Scheduling | arXiv | 2026.06 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2606.10286) |
| **PaW**: Policy and World Modeling Co-Training for Language Agents | EMNLP 2026 | 2026.06 | <kbd>Internalized</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2606.02388) |
| **COMAP**: Co-Evolving World Models and Agent Policies for LLM Agents | EMNLP 2026 | 2026.06 | <kbd>Co-Evolution</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2606.02372) |
| **ECHO**: Terminal Agents Learn World Models for Free | NeurIPS 2026 | 2026.05 | <kbd>Internalized</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2605.24517) |
| Agentifying Patient Dynamics within LLMs through Interacting with Clinical World Model | arXiv | 2026.05 | <kbd>Shared Loop</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2605.14723) |
| **MCP-Cosmos**: World Model-Augmented Agents for Complex Task Execution in MCP Environments | arXiv | 2026.05 | <kbd>Shared Loop</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2605.09131) |
| Beyond State Consistency: Behavior Consistency in Text-Based World Models | EMNLP 2026 | 2026.04 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2604.13824) |
| **UI-Oceanus**: Scaling GUI Agents with Synthetic Environmental Dynamics | Findings EMNLP 2026 | 2026.04 | <kbd>Internalized</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2604.02345) |
| World Models for Policy Refinement in StarCraft II | EMNLP 2026 | 2026.02 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2602.14857) |
| **WebWorld**: A Large-Scale World Model for Web Agent Training | ICML 2026 | 2026.02 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2602.14721) |
| Neuro-Symbolic Synergy for World Modeling | COLM 2026 | 2026.02 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2602.10480) |
| Reinforcement World Model Learning for LLM-based Agents | NeurIPS 2026 | 2026.02 | <kbd>Internalized</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2602.05842) |
| **SWE-World**: Building Software Engineering Agents in Docker-Free Environments | Findings EMNLP 2026 | 2026.02 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2602.03419) |
| **ARTIS**: Agentic Risk-Aware Test-Time Scaling via Iterative Simulation | NeurIPS 2026 | 2026.02 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2602.01709) |
| Test-Time Mixture of World Models for Embodied Agents in Dynamic Environments | ICLR 2026 | 2026.01 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2601.22647) |
| Aligning Agentic World Models via Knowledgeable Experience Learning | Findings EMNLP 2026 | 2026.01 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2601.13247) |
| **Word-to-World**: From Word to World: Can Large Language Models be Implicit Text-based World Models? | ACL 2026 | 2026 | <kbd>Internalized</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2512.18832) |
| Simulating Environments with Reasoning Models for Agent Training | arXiv | 2025.11 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2511.01824) |
| Evolving Interactive Diagnostic Agents in a Virtual Clinical Environment | arXiv | 2025.10 | <kbd>External</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2510.24654) |
| Why Do LLM Agents Fail in Exploring New Environments? A World-Modeling Perspective | Findings EMNLP 2025 | 2025.10 | <kbd>Internalized</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2510.15047) |
| **R-WoM**: Retrieval-augmented World Model For Computer-use Agents | ICLR 2026 | 2025.10 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2510.11892) |
| **SSRL**: Self-Search Reinforcement Learning | arXiv | 2025.08 | <kbd>Internalized</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2508.10874) |
| **WebSynthesis**: World-Model-Guided MCTS for Efficient WebUI-Trajectory Synthesis | arXiv | 2025.07 | <kbd>Shared Loop</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2507.04370) |
| Wide-Horizon Thinking and Simulation-Based Evaluation for Real-World LLM Planning with Multifaceted Constraints | NeurIPS 2025 | 2025.06 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2506.12421) |
| World Modelling Improves Language Model Agents | arXiv | 2025.06 | <kbd>Internalized</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2506.02918) |
| **ScreenExplorer**: Training a Vision Language Model for Diverse Exploration in Open GUI World | arXiv | 2025.05 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2505.19095) |
| **PoE-World**: Compositional World Modeling with Products of Programmatic Experts | NeurIPS 2025 | 2025.05 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2505.10819) |
| Leveraging LLM Agents and Digital Twins for Fault Handling in Process Plants | IEEE ETFA 2025 | 2025.05 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2505.02076) |
| **WebEvolver**: Enhancing Web Agent Self-Improvement with Co-evolving World Model | EMNLP 2025 | 2025.04 | <kbd>Co-Evolution</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2504.21024) |
| **RLHS**: Mitigating Misalignment in RLHF with Hindsight Simulation | Findings ACL 2026 | 2025.01 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2501.08617) |
| Mastering Board Games by External and Internal Planning with Language Models | ICML 2025 | 2024.12 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2412.12119) |
| **NavCoT**: Boosting LLM-Based Vision-and-Language Navigation via Learning Disentangled Reasoning | IEEE Trans. Pattern Anal. Mach. Intell. 2024 | 2024.03 | <kbd>Internalized</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2403.07376) |
| Learning to Learn Faster from Human Feedback with Language Model Predictive Control | RSS 2024 | 2024.02 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2402.11450) |
| **Statler**: State-Maintaining Language Models for Embodied Reasoning | ICRA 2023 | 2023.06 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2306.17840) |

</details>

<a id="substrate-structured-text-schemas"></a>

### 1.2 Structured Text & Schemas (87 (+1))

*Typed JSON records, key-value world states, and structured templates anchoring multi-turn memory.*

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{Lean World Model: Formal}}$ $\color{#656d76}{\textsf{Theorem Proving with Lean}}$ $\color{#656d76}{\textsf{World Models}}$ | $\color{#656d76}{\textsf{arXiv}}$ | $\color{#656d76}{\textsf{2026.12}}$ | $\color{#656d76}{\textsf{Internalized / Code /}}$ $\color{#656d76}{\textsf{Tools}}$ | [arXiv](https://arxiv.org/abs/2612.34760) |
| **CoWISE**: Jointly Training LLM Agents and World Models to Express and Use World Information | arXiv | 2026.12 | <kbd>Co-Evolution</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2612.18226) |
| **HarnessWorld**: Learning to Look Ahead for Efficient Recursive Self-Improvement of Agent Harnesses | arXiv | 2026.12 | <kbd>Co-Evolution</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2612.15249) |
| **AgentBlackBox**: Learning Counterfactual World Models for Debugging and Repairing Language Agents | arXiv | 2026.12 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2612.13437) |
| **PreVision**: Predict the Product, Not the Observation: Product-Level World Models for Coding Agents | arXiv | 2026.12 | <kbd>Internalized</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2612.04946) |
| **World Decision Model**: Decision-Aware World Modeling for Reliable Long-Horizon Agents | arXiv | 2026.12 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2612.00802) |

<details>
<summary><strong>View earlier 82 papers in Structured Text & Schemas</strong> (87 (+1) papers)</summary>

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| Four Logged Interactions for Control of New Shapes: A Frozen Vision-Language Model Meets Latent World Models | arXiv | 2026.11 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2611.41017) |
| **Advantage-Change Querying**: Which World-Model Errors Matter for Training Language Agents? | arXiv | 2026.11 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2611.36982) |
| **Persuasion from Within**: Model-Based Insider Attacks in Multi-Agent LLM Debate and Consensus | arXiv | 2026.11 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2611.28660) |
| Macro Control and Capability Evaluation of Black-Box World Models: A Two-Regime Framework for LLM-Agent Markets | arXiv | 2026.11 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2611.19311) |
| Large language models as oncology world models | arXiv | 2026.11 | <kbd>External</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2611.18994) |
| **MKD2World**: A Typed Spatial Markdown World Model for Web Agents | arXiv | 2026.11 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2611.06544) |
| **Jev with Foresight**: Safe Language-Guided Autonomous Driving via a Language World Model | arXiv | 2026.11 | <kbd>External</kbd> Driving | [arXiv](https://arxiv.org/abs/2611.05448) |
| **Predictive Guardrails Audit**: Predictive Safety Guardrails Do Not Always Make LLM Agents Safer | arXiv | 2026.11 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2611.02815) |
| **AWM (Read-Grounded)**: Agentic World Modeling for Agent Test-Time Scaling without Environment Replica | arXiv | 2026.10 | <kbd>Shared Loop</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2610.40927) |
| How Humans Learn Unfamiliar Worlds: A Think-Aloud Dataset on ARC-AGI-3 | arXiv | 2026.10 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.34523) |
| Steering Black-Box Large Language Model Agents with Pitfall Anticipation World Model | arXiv | 2026.10 | <kbd>Shared Loop</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.29139) |
| **GlobeBench**: Evaluating Text-Based World Model Capabilities for Scalable Environment Simulations | arXiv | 2026.10 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.22708) |
| **CivWorldBench**: Evaluating Language World Models in Structured Multi-Agent Sandbox Worlds | arXiv | 2026.10 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.16450) |
| Predict Before You Modify: Learning Improvement Dynamics for Self-Evolving Agents | arXiv | 2026.10 | <kbd>Co-Evolution</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.13991) |
| Training User Simulators with Latent Intrinsic Feedback | arXiv | 2026.10 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2610.13617) |
| Before Acting, Change the State: Prospective State Intervention for Web Agents under Deceptive Interfaces | arXiv | 2026.09 | <kbd>Shared Loop</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2609.34974) |
| The GUI Is Not the State: Diagnosing State Aliasing in GUI World Models | arXiv | 2026.09 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2609.32679) |
| **Agent-Editing World Model**: Rethinking World Modeling for LLM Agents | arXiv | 2026.09 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2609.28416) |
| World State Generator | arXiv | 2026.09 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2609.24744) |
| **World Model Science**: Self-Organized Criticality, Weak Chaos, and Metastable Belief Dynamics in Long-Horizon LLM Agents | arXiv | 2026.09 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2609.17419) |
| **StudentSim**: Training LLM-based Student Simulators | arXiv | 2026.09 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2609.01591) |
| **STEP**: State-Aware Task Estimation and Planning with Multi-Modal LLMs for Human-Robot Collaboration | IEEE RO-MAN 2026 | 2026.08 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2608.27225) |
| When Stories Evolve: Benchmarking LLM Storytelling Across Agent Architectures in Open-Ended World Simulations | arXiv | 2026.08 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2608.15654) |
| **MemWM**: Memory-Augmented Text-Based World Model | EMNLP 2026 | 2026.08 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2608.07107) |
| **FedWorld**: Scope-Aware Federation of Agent World Models | arXiv | 2026.08 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2608.01561) |
| Learning Stateful Predictive Knowledge From Experience | arXiv | 2026.07 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2607.28638) |
| The Physics of Multi-Turn Long-Horizon Planning: From Pre-training to Post-training via Single- and Multi-Teacher On-Policy Agentic Distillation | arXiv | 2026.07 | <kbd>Internalized</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2607.24720) |
| **EvolvingWorld**: An Open-Schema Framework for Co-Evolving Role-Play Agents and World Model in Interactive Literary World | Findings EMNLP 2026 | 2026.07 | <kbd>Co-Evolution</kbd> Social / User | [arXiv](https://arxiv.org/abs/2607.17250) |
| **Simulate to Generalize**: Scaling Stateful Supervision for API-calling Agents using LLM World Models | arXiv | 2026.07 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2607.16900) |
| **DSWorld**: A Data Science World Model for Efficient Autonomous Agents | arXiv | 2026.07 | <kbd>External</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2607.15901) |
| **SeerGuard**: A Safety Framework for Mobile GUI Agents via World Model Prediction | ACM MM 2026 | 2026.07 | <kbd>Shared Loop</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2607.15550) |
| **Internalizing the Future**: A Unified Agentic Training Paradigm for World Model Planning | EMNLP 2026 | 2026.06 | <kbd>Internalized</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2606.27483) |
| Towards Evaluation of Implicit Software World Models in Coding LLMs | arXiv | 2026.06 | <kbd>Shared Loop</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2606.27406) |
| **AAWM**: Beyond Next-Observation Prediction: Agent-Authored World Modeling for Sequential Decision Making | EMNLP 2026 | 2026.06 | <kbd>Internalized</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2606.25421) |
| Social World Model for Lifelong Social Intelligence | arXiv | 2026.06 | <kbd>Internalized</kbd> Social / User | [arXiv](https://arxiv.org/abs/2606.21315) |
| **See, Foresee, Act**: Intent-Aware World Modeling for Proactive Retail Assistance | arXiv | 2026.06 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2606.03371) |
| **SafeMCP**: Proactive Power Regulation for LLM Agent Defense via Environment-Grounded Look-Ahead Reasoning | ACL 2026 | 2026.06 | <kbd>Shared Loop</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2606.01991) |
| From Static Context to Calibrated Interactive RL: Mitigating Distribution Shift in Multi-turn Dialogue with Aligned Simulator | arXiv | 2026.05 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2605.26403) |
| Efficient Agentic Reasoning Through Self-Regulated Simulative Planning | arXiv | 2026.05 | <kbd>Internalized</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2605.22138) |
| Training LLM Agents for Spontaneous, Reward-Free Self-Evolution via World Knowledge Exploration | arXiv | 2026.04 | <kbd>Shared Loop</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2604.18131) |
| **Describe-Then-Act**: Proactive Agent Steering via Distilled Language-Action World Models | ECCV 2026 | 2026.03 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2603.23149) |
| **Mind over Space**: Can Multimodal Large Language Models Mentally Navigate? | arXiv | 2026.03 | <kbd>Internalized</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2603.21577) |
| Reward Prediction with Factorized World States | arXiv | 2026.03 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2603.09400) |
| World-Model Augmented Web Agents with Action Correction | arXiv | 2026.02 | <kbd>Shared Loop</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2602.15384) |
| Budget-Constrained Agentic Large Language Models: Intention-Based Planning for Costly Tool Use | arXiv | 2026.02 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2602.11541) |
| Affordances Enable Partial World Modeling with LLMs | arXiv | 2026.02 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2602.10390) |
| Debugging code world models | arXiv | 2026.02 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2602.07672) |
| **DynaWeb**: Model-Based Reinforcement Learning of Web Agents | EMNLP 2026 | 2026.01 | <kbd>Shared Loop</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2601.22149) |
| **MACRO-LLM**: LLM-Empowered Multi-Agent Collaborative Reasoning under Spatiotemporal Partial Observability | Findings EMNLP 2026 | 2026.01 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2601.09295) |
| **FOREAGENT**: Can We Predict Before Executing Machine Learning Agents? | ACL 2026 | 2026.01 | <kbd>Shared Loop</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2601.05930) |
| **MobileDreamer**: Generative Sketch World Model for GUI Agent | Findings EMNLP 2026 | 2026.01 | <kbd>Shared Loop</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2601.04035) |
| **AlignUSER**: Human-Aligned LLM Agents via World Models for Recommender System Evaluation | ACL 2026 | 2026.01 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2601.00930) |
| **MENSA**: Leveraging Mental Simulation for In-Context Policy Improvement in LLM Agents | AAMAS 2026 | 2026 | <kbd>Shared Loop</kbd> Games / Plan. | [DOI](https://doi.org/10.65109/bbrh3447) |
| **NovaWM**: An Action-Conditioned World Model for State Simulation in StarCraft II | MLNLPM 2026 | 2026 | <kbd>External</kbd> Benchmarks | [DOI](https://doi.org/10.1145/3832928.3832995) |
| Towards Foresighted AI Cooperators with LLM-driven Decision-Time Planning | AAMAS 2026 | 2026 | <kbd>Shared Loop</kbd> Social / User | [DOI](https://doi.org/10.65109/xalp4331) |
| **SPIRAL**: Symbolic LLM Planning via Grounded and Reflective Search | AAAI 2026 | 2025.12 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2512.23167) |
| **MobileWorldBench**: Towards Semantic World Modeling For Mobile Agents | EMNLP 2025 | 2025.12 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2512.14014) |
| **GTM**: Simulating the World of Tools for AI Agents | arXiv | 2025.12 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2512.04535) |
| LLM-Driven Corrective Robot Operation Code Generation with Static Text-Based Simulation | ICRA 2026 | 2025.12 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2512.02002) |
| Test-Time Adaptation for LLM Agents via Environment Interaction | ICLR 2026 | 2025.11 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2511.04847) |
| **DreamGym**: Scaling Agent Learning via Experience Synthesis | ICLR 2026 | 2025.11 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2511.03773) |
| **Kosmos**: An AI Scientist for Autonomous Discovery | arXiv | 2025.11 | <kbd>Shared Loop</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2511.02824) |
| **PlanU**: Large Language Model Reasoning through Planning under Uncertainty | NeurIPS 2025 | 2025.10 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2510.18442) |
| **UI-Simulator**: LLMs as Scalable, General-Purpose Simulators For Evolving Digital Agent Training | arXiv | 2025.10 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2510.14969) |
| Active Confusion Expression in Large Language Models: Leveraging World Models toward Better Social Reasoning | arXiv | 2025.10 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2510.07974) |
| World Model Implanting for Test-time Adaptation of Embodied Agents | ICML 2025 | 2025.09 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2509.03956) |
| Planning with Reasoning using Vision Language World Model | arXiv | 2025.09 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2509.02722) |
| Social World Models | arXiv | 2025.09 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2509.00559) |
| **LLM-BabyBench**: Can Language Models Plan in Worlds They Can Simulate? | arXiv | 2025.05 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2505.12135) |
| **Visualizing Thought**: Conceptual Diagrams Enable Robust Planning in LMMs | arXiv | 2025.03 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2503.11790) |
| World Modeling Makes a Better Planner: Dual Preference Optimization for Embodied Task Planning | ACL 2025 | 2025.03 | <kbd>Internalized</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2503.10480) |
| Language Models can Self-Improve at State-Value Estimation for Better Search | NeurIPS 2025 | 2025.03 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2503.02878) |
| **WMNav**: Integrating Vision-Language Models into World Models for Object Goal Navigation | IROS 2025 | 2025.03 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2503.02247) |
| **CODESIM**: Multi-Agent Code Generation and Problem Solving through Simulation-Driven Planning and Debugging | Findings NAACL 2025 | 2025.02 | <kbd>Shared Loop</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2502.05664) |
| A brain-inspired agentic architecture to improve planning with LLMs | Nat. Commun. 2025 | 2025 | <kbd>External</kbd> Games / Plan. | [DOI](https://doi.org/10.1038/s41467-025-63804-5) |
| Efficient Integration of External Knowledge to LLM-based World Models via Retrieval-Augmented Generation and Reinforcement Learning | Findings EMNLP 2025 | 2025 | <kbd>Shared Loop</kbd> Games / Plan. | [DOI](https://doi.org/10.18653/v1/2025.findings-emnlp.504) |
| Making Large Language Models into World Models with Precondition and Effect Knowledge | COLING 2024 | 2024.09 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2409.12278) |
| Enhancing Agent Learning through World Dynamics Modeling | EMNLP 2024 | 2024.07 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2407.17695) |
| **PreAct**: Prediction Enhances Agent's Planning Ability | COLING 2025 | 2024.02 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2402.11534) |
| Improving Planning with Large Language Models: A Modular Agentic Architecture | Nat. Commun. 2023 | 2023.10 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2310.00194) |
| Reason for Future, Act for Now: A Principled Framework for Autonomous LLM Agents with Provable Sample Efficiency | ICML 2024 | 2023.09 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2309.17382) |
| **Tachikuma**: Understading Complex Interactions with Multi-Character and Novel Objects by Large Language Models | arXiv | 2023.07 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2307.12573) |

</details>

<a id="substrate-state-deltas"></a>

### 1.3 State Deltas (37)

*Sparse action-induced state updates predicting only changed predicates or UI elements.*

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| **WORLDEDIT**: Agents Edit the Weights, a Differentiable World Model Checks and Refines Them | arXiv | 2026.12 | <kbd>Co-Evolution</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2612.21440) |
| **OSCP**: Ordered State-Change Prediction for Reinforcement Learning of Agents | arXiv | 2026.12 | <kbd>Internalized</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2612.13675) |
| **WMem**: Learning to Remember by Modeling Memory Dynamics with World Models | arXiv | 2026.11 | <kbd>Internalized</kbd> Social / User | [arXiv](https://arxiv.org/abs/2611.41270) |
| Economic World Model | arXiv | 2026.11 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2611.32663) |
| **RUBRICWORLD**: World Model-Guided Rubric Optimization for LLM Graders | arXiv | 2026.11 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2611.01986) |
| **SCOUT**: Planning under Occlusion via Object-Centric World Model Rollouts | NeurIPS 2026 | 2026.11 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2611.01600) |

<details>
<summary><strong>View earlier 31 papers in State Deltas</strong> (37 papers)</summary>

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| Language Models Learn to Improve Language Models | arXiv | 2026.10 | <kbd>Internalized</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2610.23344) |
| Look Before You Restore: Learning to Predict Before Acting for Agentic Image Restoration | arXiv | 2026.10 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.20384) |
| Language Models as AI Research World Models | arXiv | 2026.10 | <kbd>Shared Loop</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2610.12235) |
| **latent-SR**: Long-Horizon Textual World Modeling through Structured Reasoning | arXiv | 2026.10 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2610.06637) |
| **Software World Models**: From Consequence Prediction to Decision Value | arXiv | 2026.10 | <kbd>Internalized</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2610.04940) |
| **EpiWorld**: Grounding LLM Policy Agents in Epidemiological World Models | Findings EMNLP 2026 | 2026.10 | <kbd>Shared Loop</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2610.02744) |
| **Mimir**: Physics-Grounded LLM Agents for Long-Horizon Irrigation Control | arXiv | 2026.10 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.02038) |
| **Discriminative WM**: Discriminative World Models for Web Agents | Findings EMNLP 2026 | 2026.09 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2609.02885) |
| **HyperWorld**: Hypergraph-Structured State Serialization Improves Learned Textual World Models | arXiv | 2026.09 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2609.00002) |
| World-Model-Grounded LLM Planning for AUV and ASV Navigation Near Offshore Wind Farms | IROS 2026 | 2026.08 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2608.19661) |
| **GAPL**: Grounded Action-effect Policy Learning for LLM-Based Trajectory Planning | arXiv | 2026.08 | <kbd>External</kbd> Driving | [arXiv](https://arxiv.org/abs/2608.18254) |
| Agent vs. Parametric World Models: Hybrid Planning for Reliable Language Agents | arXiv | 2026.06 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2606.27806) |
| **Reason--Imagine--Act**: Closed-Loop LLM Decision Making with World Models for Autonomous Driving | IEEE ITSC 2026 | 2026.05 | <kbd>Shared Loop</kbd> Driving | [arXiv](https://arxiv.org/abs/2605.24004) |
| **EnvSimBench**: A Benchmark for Evaluating and Improving LLM-Based Environment Simulation | arXiv | 2026.05 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2605.07247) |
| **ICPRL**: Acquiring Physical Intuition from Interactive Control | arXiv | 2026.03 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2603.13295) |
| **SafePred**: A Predictive Guardrail for Computer-Using Agents via World Models | arXiv | 2026.02 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2602.01725) |
| **World of Workflows**: A Benchmark for Bringing World Models to Enterprise Systems | arXiv | 2026.01 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2601.22130) |
| **Dyna-Mind**: Learning to Simulate from Experience for Better AI Agents | ICLR 2026 | 2025.10 | <kbd>Internalized</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2510.09577) |
| **CWM**: An Open-Weights LLM for Research on Code Generation with World Models | arXiv | 2025.10 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2510.02387) |
| What-If Analysis of Large Language Models: Explore the Game World Using Proactive Thinking | arXiv | 2025.09 | <kbd>Shared Loop</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2509.04791) |
| **WorldLLM**: Improving LLMs' world modeling using curiosity-driven theory-making | Conference on Reinforcement Learning... 2025 | 2025.06 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2506.06725) |
| **Dyna-Think**: Synergizing Reasoning, Acting, and World Model Simulation in AI Agents | arXiv | 2025.06 | <kbd>Internalized</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2506.00320) |
| **AndroidWMSearch**: Mobile Agents Tree Search With World Model | IEEE ICPADS 2025 | 2025 | <kbd>Shared Loop</kbd> Web / GUI | [DOI](https://doi.org/10.1109/icpads67057.2025.11323094) |
| **WMA**: Web Agents with World Models: Learning and Leveraging Environment Dynamics in Web Navigation | ICLR 2025 | 2025 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2410.13232) |
| LLM-Based World Models Can Make Decisions Solely, But Rigorous Evaluations are Needed | TMLR 2024 | 2024.11 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2411.08794) |
| **Safe Planner**: Empowering Safety Awareness in Large Pre-Trained Models for Robot Task Planning | AAAI 2025 | 2024.11 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2411.06920) |
| **WebDreamer**: Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents | TMLR 2025 | 2024.11 | <kbd>Shared Loop</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2411.06559) |
| **WALL-E**: World Alignment by Rule Learning Improves World Model-based LLM Agents | arXiv | 2024.10 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2410.07484) |
| **Points2Plans**: From Point Clouds to Long-Horizon Plans with Composable Relational Dynamics | ICRA 2025 | 2024.08 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2408.14769) |
| **LLM-State**: Open World State Representation for Long-horizon Task Planning with Large Language Model | arXiv | 2023.11 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2311.17406) |
| **RAP**: Reasoning with Language Model is Planning with World Model | EMNLP 2023 | 2023.05 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2305.14992) |

</details>

<a id="substrate-symbolic-graphs"></a>

### 1.4 Symbolic Graphs (62)

*Entity-relation knowledge graphs, transition graphs, and discrete-time Markov models.*

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| **Closure**: Treating Reasoning as a Cost in Open-World Agentic Planning | arXiv | 2026.12 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2612.20708) |
| **GraphGit**: A Robotic Manipulation System with Scene-Graph Memory and Checkable World Modeling | arXiv | 2026.12 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2612.13192) |
| **WebLinker**: State-Transition Graph Guided Trajectory Synthesis for Autonomous Web Agents | arXiv | 2026.12 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2612.13085) |
| Beyond Future Views: Exploring Future-State World Models for Vision-Language Navigation | arXiv | 2026.11 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2611.27418) |
| Creating Hybrid Interactive Narrative Systems with LLM: From Formal Description to Evaluation | IEEE ICTAI 2026 | 2026.11 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2611.02807) |
| **WorldSketch**: Sketching World Models for Zero-Shot Mobile Manipulation | arXiv | 2026.11 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2611.00513) |

<details>
<summary><strong>View earlier 56 papers in Symbolic Graphs</strong> (62 papers)</summary>

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| **TESS**: LLM-guided Translation, Exploration, Simulation, and Search for Embodied Task Planning | Findings EMNLP 2026 | 2026.10 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2610.25930) |
| **OntoAct**: Hypothesis-Based Neuro-Symbolic Agents through Ontological Abstraction | arXiv | 2026.10 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.21983) |
| **RoleWorld**: Knowledge Transfer in World Modeling with Functional Role Abstractions | arXiv | 2026.10 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.13172) |
| **EvoBelief**: Falsifiable World Models for Self-Improving LLM Agents | arXiv | 2026.10 | <kbd>Shared Loop</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.12789) |
| Safe, Persistent, and Evolving Agent Harness for Understanding Partially Observable Worlds | arXiv | 2026.10 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2610.11552) |
| **LLM-IDEA**: Identifiability-Driven Experimental Agent for Autonomous Discovery of Mechanistic World Models | arXiv | 2026.10 | <kbd>External</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2610.11253) |
| **Ego2World**: Compiling Egocentric Cooking Videos into Executable Worlds for Belief-State Planning | arXiv | 2026.10 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2610.02715) |
| When Do Causal World Models Help Modular LLM Agents | arXiv | 2026.10 | <kbd>Shared Loop</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2610.00012) |
| Heavy-Tailed Memory Traces in Long-Horizon Language Agents | arXiv | 2026.10 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2610.00010) |
| **PrecogUI**: Proactive GUI Agents via Pre-cognitive Simulation and Experience Retrieval | arXiv | 2026.09 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2609.36923) |
| **DEEPREWIND**: Predicting and Repairing Premature Commitments in Deep Research Agents | arXiv | 2026.09 | <kbd>Shared Loop</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2609.36344) |
| **World Agent**: Can Language Models Keep a World Running? | arXiv | 2026.09 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2609.32692) |
| **GAVEL**: Graph World Models for Verified and Efficient Long-Horizon LLM Task Planning | arXiv | 2026.09 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2609.19315) |
| Token Efficient Task Execution via Application Behavior Modeling for Web Agents | arXiv | 2026.09 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2609.13491) |
| **Model Discovery Agent**: LLM-assisted Bayesian experiment design for data-efficient discovery of mechanistic world models | arXiv | 2026.08 | <kbd>External</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2608.09696) |
| **NeSyFS**: A Neuro-symbolic Fast-Slow Thinking Framework for LLM Agent under Partial Observability | arXiv | 2026.07 | <kbd>Shared Loop</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2607.28942) |
| Repair the Amplifier, Not the Symptom: Stable World-Model Correction for Agent Rollouts | arXiv | 2026.07 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2607.01767) |
| Can Agents Infer Environment from Interaction? Evidence from Agentic Automata Learning | arXiv | 2026.06 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2606.16576) |
| **SIMMER**: Benchmarking Latent Failures in LLM Executable Planning with a World Model | COLM 2026 | 2026.06 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2606.14574) |
| **ProPlay**: Procedural World Models for Self-Evolving LLM Agents | arXiv | 2026.06 | <kbd>Co-Evolution</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2606.12780) |
| Learning Explicit Behavioral Models with Adaptive Questions and World-Model Probes | arXiv | 2026.06 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2606.07127) |
| **VeriTrace**: Evolving Mental Models for Deep Research Agents | Findings EMNLP 2026 | 2026.05 | <kbd>External</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2605.26081) |
| **OSCToM**: RL-Guided Adversarial Generation for High-Order Theory of Mind | arXiv | 2026.05 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2605.20423) |
| Embodied Multi-Agent Coordination by Aligning World Models Through Dialogue | SIGDIAL 2026 | 2026.05 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2605.12920) |
| **AGEL-Comp**: A Neuro-Symbolic Framework for Compositional Generalization in Interactive Agents | Lecture Notes in Networks and Systems 2026 | 2026.04 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2604.26522) |
| **Aether**: Network Validation Using Agentic AI and Digital Twin | arXiv | 2026.04 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2604.18233) |
| Agentic LLM Planning via Step-Wise PDDL Simulation: An Empirical Characterisation | arXiv | 2026.03 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2603.06064) |
| **ActionEngine**: From Reactive to Programmatic Web Agents via State Machine Memory | arXiv | 2026.02 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2602.20502) |
| **K-Search**: LLM Kernel Generation via Co-Evolving Intrinsic World Model | arXiv | 2026.02 | <kbd>Co-Evolution</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2602.19128) |
| **PathWise**: Planning through World Model for Automated Heuristic Design via Self-Evolving LLMs | ICML 2026 | 2026.01 | <kbd>Co-Evolution</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2601.20539) |
| **DR. WELL**: Dynamic Reasoning and Learning with Symbolic World Model for Embodied LLM-Based Multi-Agent Collaboration | NeurIPS 2025 | 2025.11 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2511.04646) |
| **WebATLAS**: An LLM Agent with Experience-Driven Memory and Action Simulation | arXiv | 2025.10 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2510.22732) |
| Imaginative World Modeling with Scene Graphs via VLM for Object Navigation | IEEE Robot. Autom. Lett. 2025 | 2025.08 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2508.06990) |
| **ProbGuard**: Proactive Runtime Monitoring for LLM Agent Safety via Probabilistic Prediction | ASE 2025 | 2025.08 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2508.00500) |
| **PSALM-V**: Automating Symbolic Planning in Interactive Visual Environments with Large Language Models | ICRA 2026 | 2025.06 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2506.20097) |
| Adaptive Domain Modeling with Language Models: A Multi-Agent Approach to Task Planning | IEEE CASE 2025 | 2025.06 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2506.19592) |
| Unlocking Smarter Device Control: Foresighted Planning with a World Model-Driven Code Execution Approach | Findings EMNLP 2025 | 2025.05 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2505.16422) |
| Building a Stable Planner: An Extended Finite State Machine Based Planning Module for Mobile GUI Agent | arXiv | 2025.05 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2505.14141) |
| Learning Hierarchical Domain Models Through Environment-Grounded Interaction | arXiv | 2025.05 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2505.13497) |
| **Imagine, Verify, Execute**: Memory-Guided Agentic Exploration with Vision-Language Models | CoRL 2025 | 2025.05 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2505.07815) |
| Deliberate Planning in Language Models with Symbolic Representation | ACS 2025 | 2025.05 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2505.01479) |
| **TEXT2WORLD**: Benchmarking Large Language Models for Symbolic World Model Generation | ACL 2025 | 2025.02 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2502.13092) |
| Generating Symbolic World Models via Test-time Scaling of Large Language Models | TMLR 2025 | 2025.02 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2502.04728) |
| **PIANIST**: Learning Partially Observable World Models with LLMs for Multi-Agent Decision Making | NeurIPS 2024 | 2024.11 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2411.15998) |
| **ADAM**: An Embodied Causal Agent in Open-World Environments | ICLR 2025 | 2024.10 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2410.22194) |
| **CLIMB**: Language-Guided Continual Learning for Task Planning with Iterative Model Building | ICRA 2025 | 2024.10 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2410.13756) |
| **DAVIS**: Planning Agent with Knowledge Graph-Powered Inner Monologue | Findings EMNLP 2024 | 2024.10 | <kbd>External</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2410.09252) |
| Deliberate Reasoning in Language Models as Structure-Aware Planning with an Accurate World Model | ACL 2024 | 2024.10 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2410.03136) |
| Leveraging Environment Interaction for Automated PDDL Translation and Planning with Large Language Models | NeurIPS 2024 | 2024.07 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2407.12979) |
| How Language Models Extrapolate Outside the Training Data: A Case Study in Textualized Gridworld | arXiv | 2024.06 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2406.15275) |
| Can Language Models Serve as Text-Based World Simulators? | ACL 2024 | 2024.06 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2406.06485) |
| Language Models Can Infer Action Semantics for Symbolic Planners from Environment Feedback | NAACL 2025 | 2024.06 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2406.02791) |
| **InterPreT**: Interactive Predicate Learning from Language Feedback for Generalizable Task Planning | RSS 2024 | 2024.05 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2405.19758) |
| **RoboEXP**: Action-Conditioned Scene Graph via Interactive Exploration for Robotic Manipulation | CoRL 2024 | 2024.02 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2402.15487) |
| **Position**: LLMs Can't Plan, But Can Help Planning in LLM-Modulo Frameworks | ICML 2024 | 2024.02 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2402.01817) |
| **LLM+PDDL**: Leveraging Pre-trained Large Language Models to Construct and Utilize World Models for Model-based Task Planning | NeurIPS 2023 | 2023.05 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2305.14909) |

</details>

<a id="substrate-explicit-belief-carriers"></a>

### 1.5 Explicit Belief Carriers (55)

*Current latent-state posteriors (H = 0), probability tables, and Theory-of-Mind information sets.*

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| **FleetAlign**: Aligning Embodied Multi-Agent Systems against Compounding Gray Failure | arXiv | 2026.12 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2612.23083) |
| **CoMind**: A world-modelling account of long-term theory of mind in humans and machines | arXiv | 2026.12 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2612.22006) |
| **ShopMind**: A Mental World Model for Personalized and Realistic E-Commerce User Simulation | arXiv | 2026.11 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2611.11897) |
| Can You Predict the Next Mind in the Symphony? Toward Multi-Turn Multi-Party Mental World Modeling | arXiv | 2026.11 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2611.02988) |
| **Social-WM-EvalGap**: The Social World Model Evaluation Gap | NeurIPS 2026 | 2026.10 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2610.33014) |
| Failure Recovery via Belief Updates and World Modeling for Long-Horizon Agents | arXiv | 2026.10 | <kbd>Shared Loop</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2610.18082) |

<details>
<summary><strong>View earlier 49 papers in Explicit Belief Carriers</strong> (55 papers)</summary>

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| **ANTE**: Anticipate, Then Execute -- Learning Internal World Models for Coding Agents from Verified Beliefs | arXiv | 2026.10 | <kbd>Internalized</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2610.15368) |
| **JANUS**: Enhancing Long-Horizon Autonomous Research with Co-Evolving World Models | arXiv | 2026.10 | <kbd>Co-Evolution</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2610.13194) |
| **MIMESIS**: Learning User Simulators as Training Environments for Interactive Agents | arXiv | 2026.10 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2610.09484) |
| Beyond Prediction: Steering VLM Agents with Retrospective World Modeling | NeurIPS 2026 | 2026.09 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2609.39101) |
| Proactive Dialogue Policy Optimization via Cognitive-State Transition | arXiv | 2026.09 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2609.34948) |
| **Belief-State Engine**: Augmenting LLMs for Principled Planning Under Partial Observability | arXiv | 2026.09 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2609.10036) |
| Belief-Calibrated Optimization: An Explicit World Model for Agentic Optimization | arXiv | 2026.09 | <kbd>Shared Loop</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2609.01861) |
| **BB-WM**: Towards a belief-based world model for LLM agents | arXiv | 2026.09 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2609.00455) |
| Structured LLM Reasoning for Zero-Shot Human--Robot Coordination Under Hidden Goals | arXiv | 2026.08 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2608.04309) |
| Agentic Incident Response through Digital Twin-Enhanced Multiscale Planning | ESORICS 2026 | 2026.08 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2608.02422) |
| Mental World Modeling | arXiv | 2026.07 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2607.27201) |
| Reward-Driven LLM Agent Workflows: Synthesizing POMDP Routing and Self-Correction for Autonomous Decision-Making | arXiv | 2026.07 | <kbd>Shared Loop</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2607.17038) |
| Measuring Harness-Induced Belief Divergence in Multi-Step LLM Agents | arXiv | 2026.07 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2607.04528) |
| Ask the World Before Acting: Environment Probing for Calibrated Agent World Models | arXiv | 2026.06 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2606.31422) |
| Cognitive World Model for Progressive BDI/E Trajectory Evaluation of Conversational Agents | arXiv | 2026.06 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2606.29495) |
| Textual Belief States for World Models: Identifiable Representation Learning Under Strict Mediation | arXiv | 2026.06 | <kbd>Internalized</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2606.27681) |
| Model Validation of Agentic AI Systems: A POMDP-Based Framework for Belief-State, Forecast, and Policy Validation | arXiv | 2026.06 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2606.17383) |
| **MedGenesis**: Toward a World Model for Autonomous Clinical and Translational Research | medRxiv 2026 | 2026.06 | <kbd>External</kbd> Sci. / Clinical | [DOI](https://doi.org/10.64898/2026.06.14.26355612) |
| Know You Before You Speak: User-State Modeling for LLM Personalization in Multi-Turn Conversation | arXiv | 2026.05 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2605.24647) |
| Rewarding Beliefs, Not Actions: Consistency-Guided Credit Assignment for Long-Horizon Agents | arXiv | 2026.05 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2605.20061) |
| The Context Gathering Decision Process: A POMDP Framework for Agentic Search | arXiv | 2026.05 | <kbd>Shared Loop</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2605.07042) |
| Distilling Bayesian Belief States into Language Models for Auditable Negotiation | arXiv | 2026.05 | <kbd>Internalized</kbd> Social / User | [arXiv](https://arxiv.org/abs/2605.04507) |
| **TriEx**: A Game-based Tri-View Framework for Explaining Internal Reasoning in Multi-Agent LLMs | ACL 2026 | 2026.04 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2604.20043) |
| **Seeing Isn't Believing**: Mitigating Belief Inertia via Active Intervention in Embodied Agents | Findings ACL 2026 | 2026.04 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2604.17252) |
| **Readable Minds**: Emergent Theory-of-Mind-Like Behavior in LLM Poker Agents | arXiv | 2026.04 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2604.04157) |
| User Simulator-Guided Multi-Turn Preference Optimization for Reasoning LLM-based Conversational Recommendation | arXiv | 2026.04 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2604.03671) |
| Adaptive Theory of Mind for LLM-based Multi-Agent Coordination | AAAI 2026 | 2026.03 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2603.16264) |
| Dynamic Theory of Mind as a Temporal Memory Problem: Evidence from Large Language Models | arXiv | 2026.03 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2603.14646) |
| Scaling Inference-Time Computation via Opponent Simulation: Enabling Online Strategic Adaptation in Repeated Negotiation | ICML 2026 | 2026.02 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2602.19309) |
| **Theory of Space**: Can Foundation Models Construct Spatial Beliefs through Active Exploration? | ICLR 2026 | 2026.02 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2602.07055) |
| **PRISM**: Planning with Belief under Incomplete World Models | IEEE RO-MAN 2026 | 2026 | <kbd>External</kbd> Embodied / VLN | [DOI](https://doi.org/10.1109/ro-man72286.2026.11714809) |
| **Align While Search**: Belief-Guided Exploratory Inference for World-Grounded Embodied Agents | CVPR 2026 | 2025.12 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2512.24461) |
| Active Intelligence in Video Avatars via Closed-loop World Modeling | CVPR 2026 | 2025.12 | <kbd>Shared Loop</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2512.20615) |
| Multilingual Agent-Based World Modeling for Social Science | COLM 2025 | 2025.12 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2512.07195) |
| **Ask WhAI**: Probing Belief Formation in Role-Primed LLM Agents | EPiC Series in Technology 2025 | 2025.11 | <kbd>Shared Loop</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2511.14780) |
| **PhysVLM-AVR**: Active Visual Reasoning for Multimodal Large Language Models in Physical Environments | NeurIPS 2025 | 2025.10 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2510.21111) |
| **VAGEN**: Reinforcing World Model Reasoning for Multi-Turn VLM Agents | NeurIPS 2025 | 2025.10 | <kbd>Internalized</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2510.16907) |
| Infusing Theory of Mind into Socially Intelligent LLM Agents | Findings ACL 2026 | 2025.09 | <kbd>Internalized</kbd> Social / User | [arXiv](https://arxiv.org/abs/2509.22887) |
| General Agentic Planning Through Simulative Reasoning with World Models | arXiv | 2025.07 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2507.23773) |
| CoEx Co-evolving World-model and Exploration | EMNLP 2025 | 2025.07 | <kbd>Co-Evolution</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2507.22281) |
| **Simulating Before Planning**: Constructing Intrinsic User World Model for User-Tailored Dialogue Policy Planning | SIGIR 2025 | 2025.04 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2504.13643) |
| **SocioVerse**: A World Model for Social Simulation Powered by LLM Agents and A Pool of 10 Million Real-World Users | arXiv | 2025.04 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2504.10157) |
| Enhancing Personalized Multi-Turn Dialogue with Curiosity Reward | NeurIPS 2025 | 2025.04 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2504.03206) |
| **ToM-agent**: Large Language Models as Theory of Mind Aware Generative Agents with Counterfactual Reflection | arXiv | 2025.01 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2501.15355) |
| Agentic Feedback Loop Modeling Improves Recommendation and User Simulation | SIGIR 2024 | 2024.10 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2410.20027) |
| **Hypothetical Minds**: Scaffolding Theory of Mind for Multi-Agent Tasks with Large Language Models | ICLR 2025 | 2024.07 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2407.07086) |
| **Uncertainty of Thoughts**: Uncertainty-Aware Planning Enhances Information Seeking in Large Language Models | NeurIPS 2024 | 2024 | <kbd>Shared Loop</kbd> Benchmarks | [DOI](https://doi.org/10.52202/079017-0762) |
| Theory of Mind for Multi-Agent Collaboration via Large Language Models | EMNLP 2023 | 2023.10 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2310.10701) |
| Enhancing Common Ground Alignment and Negotiation through Theory of Mind Modeling | arXiv | 2023.06 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2306.15253) |

</details>

<a id="substrate-executable-code-pddl"></a>

### 1.6 Executable Code & PDDL (69 (+1))

*Synthesized Python simulators, SQL/MCP sandboxes, and PDDL planning domain definitions.*

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{A Declared World as}}$ $\color{#656d76}{\textsf{a Guard for Self-Driving:}}$ $\color{#656d76}{\textsf{Language-Model Decisions at Junctions}}$ $\color{#656d76}{\textsf{Whose Signal Cannot Be}}$ $\color{#656d76}{\textsf{Read}}$ | $\color{#656d76}{\textsf{Preprint 2026}}$ | $\color{#656d76}{\textsf{2026.12}}$ | $\color{#656d76}{\textsf{External / Driving}}$ | [DOI](https://doi.org/10.20944/preprints202612.1600.v1) |
| **EES**: From Manuals to Worlds: Synthesizing Executable Enterprise Environments for LLM Agents | NeurIPS 2026 Workshop | 2026.12 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2612.23819) |
| **4DCodeArena**: Benchmarking Coding Agents for Executable 4D World Modeling | arXiv | 2026.12 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2612.22564) |
| **EquationsNotNetworks**: Equations, Not Networks: LLM-Written Robot Models for Data-Efficient Control from One Video | arXiv | 2026.12 | <kbd>Co-Evolution</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2612.16265) |
| **The Idea Gap**: Why Open LLM Agents Fail New Environments | arXiv | 2026.12 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2612.08999) |
| **MedLean**: A Modest Step Toward Reviving Formal Medical Verification as a Safety World Model in the Era of MLLMs | arXiv | 2026.12 | <kbd>External</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2612.06157) |

<details>
<summary><strong>View earlier 64 papers in Executable Code & PDDL</strong> (69 (+1) papers)</summary>

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| **RoMA**: VLM as Universal Robot Policy via Environment Scaling | arXiv | 2026.11 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2611.41797) |
| **PlaySmith**: From Watching to Playing: Auto-Playing Video Games with a Self-Constructed Code World Model | arXiv | 2026.11 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2611.35702) |
| Do We Still Need Reinforcement Learning When We Can Read the World Model? | arXiv | 2026.11 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2611.34656) |
| Think Once, Act Fast: Cost-Effective Recursive Self-Improvement for Decision Model Harness | arXiv | 2026.11 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2611.22432) |
| **POSG-Eval**: Evaluating LLM-Generated World Models for Neuro-Symbolic Reasoning | arXiv | 2026.11 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2611.14419) |
| Agentic World Action Models | arXiv | 2026.10 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2610.30136) |
| Axiomatic World Modeling for Physics Reasoning | NeurIPS 2026 | 2026.10 | <kbd>Internalized</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.24519) |
| Write Once, Plan Many: Building Reusable Visual Planning Systems from One Scene | arXiv | 2026.10 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.19234) |
| **ExeWorldBench**: Benchmarking Code-Based Executable 3D World Modeling | arXiv | 2026.10 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2610.15166) |
| **MEMENTO 3**: Model-Based Recursive Self-Improvement through Reflective Rulebooks | arXiv | 2026.10 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2610.11794) |
| **WorldSolver**: Can LLM Agents Simulate the Physical Dynamics via Solver Generation? | arXiv | 2026.10 | <kbd>External</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2610.08720) |
| **Video2World**: Benchmarking Coding Agents for Interactive World Modeling from Embodied Videos | arXiv | 2026.10 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2610.04432) |
| **ReFract**: Benchmarking Perspective Awareness in Language Model Agents with Text World Models | NeurIPS 2026 | 2026.10 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.03356) |
| **Kepler**: Auditable World Models for ARC-AGI-3 | NeurIPS 2026 | 2026.10 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.00834) |
| **Schema**: Discovering Unknown Environments via Agentic Program Induction | arXiv | 2026.09 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2609.39140) |
| **Asking the World**: Generalist Physical Reasoning through Agentic World Modeling and Probing | arXiv | 2026.09 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2609.39135) |
| **CompoWorld**: Compositional Environment Scaling for General Agents | arXiv | 2026.09 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2609.33665) |
| **COUNTERMEM**: World-Model Verified Counter-Factual Memory for Language Agents | arXiv | 2026.09 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2609.31874) |
| World-Time Compute with Verified Code World Models | arXiv | 2026.09 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2609.09163) |
| **WebWorld**: The Browser as a World Model for Self-Improving Web Code | EMNLP 2026 | 2026.08 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2608.30530) |
| An Enclosed Mode Is a Gauge Choice: Topology Relative to Reach in Certified Code World Models | arXiv | 2026.08 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2608.28541) |
| **Code as Worlds**: Agentic Discovery of Executable World Representations for Physical Reasoning | arXiv | 2026.08 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2608.27549) |
| **WM-R1**: Training GUI Agents to Reason and leverage World Models with Reinforcement Learning | arXiv | 2026.08 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2608.27508) |
| Agentic Game Development as a Verifiable Trajectory Data Engine for Scaling World Models | arXiv | 2026.08 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2608.25518) |
| An Omitted Mode Is a Rare Rule: The Sampling-Verification Danger Law in Continuous Code World Models | arXiv | 2026.08 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2608.17956) |
| **Twin**: Playing an Unknown Game with a Test-Time Digital Twin | AAAI 2027 | 2026.08 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2608.14490) |
| Scaling Automatic Research Agents via World Models | arXiv | 2026.08 | <kbd>External</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2608.12564) |
| **AppDeltaWorld**: Transition-Grounded Delta Code World Model for Mobile GUI Agents | arXiv | 2026.08 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2608.05891) |
| **PhysMind**: From Video to Executable Worlds for Training-Free Physical Reasoning | arXiv | 2026.08 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2608.04575) |
| **Tycho**: Active Abstraction with Programmatic World Models for ARC-AGI-3 | arXiv | 2026.07 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2607.28287) |
| **Agentic Real2Sim**: Physics-based World Modeling with Vision-Language Agents | arXiv | 2026.07 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2607.19190) |
| Reflective Agentic Physics Control for Physically Plausible Video Generation | arXiv | 2026.07 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2607.16355) |
| **ToolVerse**: Unlocking Massive Environments and Long-Horizon Tasks for Agentic Reinforcement Learning | arXiv | 2026.07 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2607.15660) |
| Do Coding Agents Need Executable World Models, Simplification, and Verification to Solve ARC-AGI-3? | arXiv | 2026.07 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2607.15439) |
| **Play-Adequacy**: When a Verified World Model Still Loses: Play-Adequacy vs Prediction-Accuracy in LLM-Synthesized Code World Models | arXiv | 2026.07 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2607.14169) |
| Object-Centric Environment Modeling for Agentic Tasks | arXiv | 2026.07 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2607.02846) |
| **OPINE-World**: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3 | arXiv | 2026.07 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2607.01531) |
| **Mind-Studio**: Executable World Models with Lookahead Evaluation for Partially Observable Games | arXiv | 2026.06 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2606.16070) |
| **Simulate, Reason, Decide**: Scientific Reasoning with LLMs for Simulation-Driven Decision Making | arXiv | 2026.06 | <kbd>External</kbd> Sci. / Clinical | [arXiv](https://arxiv.org/abs/2606.04505) |
| Scaling Agentic Capabilities via Grounded Interaction Synthesis | ACM SIGKDD 2026 | 2026.06 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2606.02001) |
| **PatchWorld**: Gradient-Free Optimization of Executable World Models for Agent Environments | arXiv | 2026.05 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2605.30880) |
| **Baba in Wonderland**: Online Self-Supervised Dynamics Discovery for Executable World Models | NeurIPS 2026 | 2026.05 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2605.16725) |
| Learning POMDP World Models from Observations with Language-Model Priors | NeurIPS 2026 | 2026.05 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2605.13740) |
| Executable World Models for ARC-AGI-3 in the Era of Coding Agents | Artificial General Intelligence 2026 | 2026.05 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2605.05138) |
| Learning Reasoning World Models for Parallel Code | COLM 2026 | 2026.04 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2604.20926) |
| **Agent-World**: Scaling Real-World Environment Synthesis for Evolving General Agent Intelligence | arXiv | 2026.04 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2604.18292) |
| Towards a Neural Debugger for Python | arXiv | 2026.03 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2603.09951) |
| Specification-Driven Generation and Evaluation of Discrete-Event World Models via the DEVS Formalism | arXiv | 2026.03 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2603.03784) |
| Code World Models for Parameter Control in Evolutionary Algorithms | arXiv | 2026.02 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2602.22260) |
| **AWM (Infinity)**: Agent World Model: Infinity Synthetic Environments for Agentic Reinforcement Learning | ICML 2026 | 2026.02 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2602.10090) |
| **Code2World**: A GUI World Model via Renderable Code Generation | NeurIPS 2026 | 2026.02 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2602.09856) |
| Codified Finite-state Machines for Role-playing | ICLR 2026 | 2026.02 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2602.05905) |
| Generative Visual Code Mobile World Models | ICML 2026 | 2026.02 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2602.01576) |
| Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents | arXiv | 2026.02 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2602.00929) |
| **CASSANDRA**: Programmatic and Probabilistic Learning and Inference for Stochastic World Modeling | arXiv | 2026.01 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2601.18620) |
| The World Is a Hypothesis: Epistemic Control for Executable World-Model Agents in Novel Interactive Environments | Research Square 2026 | 2026 | <kbd>External</kbd> Benchmarks | [DOI](https://doi.org/10.21203/rs.3.rs-10462949/v1) |
| **Agent2World**: Learning to Generate Symbolic World Models via Adaptive Multi-Agent Feedback | NeurIPS 2026 | 2025.12 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2512.22336) |
| **VDAWorld**: World Modelling via VLM-Directed Abstraction and Simulation | SIGGRAPH Asia 2026 | 2025.12 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2512.11061) |
| **WALL-E 2.0**: World Alignment by NeuroSymbolic Learning improves World Model-based LLM Agents | NeurIPS 2025 | 2025.04 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2504.15785) |
| **Embodied Agent Interface**: Benchmarking LLMs for Embodied Decision Making | NeurIPS 2024 | 2024.10 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2410.07166) |
| Grounding Large Language Models In Embodied Environment With Imperfect World Models | arXiv | 2024.10 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2410.02742) |
| Automating Thought of Search: A Journey Towards Soundness and Completeness | ICAPS 2024 | 2024.08 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2408.11326) |
| **WorldCoder, a Model-Based LLM Agent**: Building World Models by Writing Code and Interacting with the Environment | NeurIPS 2024 | 2024.02 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2402.12275) |
| **ByteSized32**: A Corpus and Challenge Task for Generating Task-Specific World Models Expressed as Text Games | EMNLP 2023 | 2023.05 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2305.14879) |

</details>

<a id="substrate-pixel-video-rollouts"></a>

### 1.7 Pixel / Video Rollouts (33 (+3))

*Action-conditioned image/video predictors generating future visual frames or GUI screens.*

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{Rehearsal: Scalable World Model-Based}}$ $\color{#656d76}{\textsf{Reinforcement Learning for Embodied}}$ $\color{#656d76}{\textsf{Intelligence}}$ | $\color{#656d76}{\textsf{arXiv}}$ | $\color{#656d76}{\textsf{2026.12}}$ | $\color{#656d76}{\textsf{External / Embodied /}}$ $\color{#656d76}{\textsf{VLN}}$ | [arXiv](https://arxiv.org/abs/2612.34257) |
| $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{UniPLM: Unified Physical Language}}$ $\color{#656d76}{\textsf{Model for Autonomous Driving}}$ | $\color{#656d76}{\textsf{arXiv}}$ | $\color{#656d76}{\textsf{2026.12}}$ | $\color{#656d76}{\textsf{Shared Loop / Driving}}$ | [arXiv](https://arxiv.org/abs/2612.28074) |
| $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{HWM-0 Technical Report: Scaling}}$ $\color{#656d76}{\textsf{Robot Learning through Unified}}$ $\color{#656d76}{\textsf{World Modeling}}$ | $\color{#656d76}{\textsf{arXiv}}$ | $\color{#656d76}{\textsf{2026.12}}$ | $\color{#656d76}{\textsf{Internalized / Embodied /}}$ $\color{#656d76}{\textsf{VLN}}$ | [arXiv](https://arxiv.org/abs/2612.24933) |
| **Robotic Reward-R1**: RL-Based Reward Model Training for World-Model-Driven VLA Policy | arXiv | 2026.12 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2612.19314) |
| **VTA**: Visual Thought Action Model: Grounding Video Foundation Models for Generalizable Robot Manipulation | arXiv | 2026.12 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2612.19032) |
| **DASHWORLD**: Benchmarking Visual World Modeling on Dashboards | arXiv | 2026.12 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2612.17885) |

<details>
<summary><strong>View earlier 30 papers in Pixel / Video Rollouts</strong> (33 (+3) papers)</summary>

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| **DriveVerse**: Agentic Driving World Modeling for Generation, Simulation and Evaluation | arXiv | 2026.12 | <kbd>External</kbd> Driving | [arXiv](https://arxiv.org/abs/2612.17071) |
| **Steer-S1**: Scaling World-Action Models via Steerability Pretraining | arXiv | 2026.12 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2612.15277) |
| **WASD**: Writing Agents Steer Dreams | arXiv | 2026.12 | <kbd>Co-Evolution</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2612.02446) |
| **FaB-Fly**: Foresight and Backtracking for Aerial Vision-and-Language Navigation | arXiv | 2026.12 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2612.01211) |
| **PAN 2**: Joint Conceptual and Perceptual Modeling Enables World Simulation and Simulative Reasoning | arXiv | 2026.11 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2611.38268) |
| **RAG-PJ**: Computer-Use Agents Gain Little Benefit from a World Model When Conditioned on Tutorials | arXiv | 2026.11 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2611.04073) |
| **Agima**: Train An Imaginative Agent | arXiv | 2026.10 | <kbd>Co-Evolution</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.26845) |
| **EmbodiedWorld-200K**: Toward Embodied World Agents via Embodied-Planning Dataset and Interactive World Models | NeurIPS 2026 | 2026.10 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2610.25959) |
| **LAW**: Unifying Language, Action, and World Modeling for Agentic Physical Intelligence | arXiv | 2026.10 | <kbd>Co-Evolution</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2610.23334) |
| **CoWorld Reasoner**: Agentic Multimodal Reasoning with the Evolving Video World Model-Driven Harness | arXiv | 2026.10 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2610.21910) |
| **Imagine to Act**: High-Fidelity Data Synthesis via Image Editing World Model for Scalable GUI Agent Training | arXiv | 2026.10 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2610.05861) |
| **AutoGUIWorld**: Image Generators as Visual World Models for GUI Agent | arXiv | 2026.10 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2610.01215) |
| **VeriScene**: Reconstructing Crime Scenes from Legal Evidence via World-Model Agent | arXiv | 2026.09 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2609.08342) |
| **VeriPhy**: Agentic Physical Reasoning for World Model Evaluation and Refinement | arXiv | 2026.09 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2609.03153) |
| **GUI-CC**: Benchmarking Contextual Consistency of GUI World Models as Agent Environments | Findings EMNLP 2026 | 2026.09 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2609.00048) |
| **STP**: Scaling GUI Agents with Visual State Transitions | arXiv | 2026.07 | <kbd>Internalized</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2607.24112) |
| How Mobile World Model Guides GUI Agents? | arXiv | 2026.05 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2605.10347) |
| **DreamPlan**: Efficient Reinforcement Fine-Tuning of Vision-Language Planners via Video World Models | arXiv | 2026.03 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2603.16860) |
| Computer-using world model | arXiv | 2026.02 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2602.17365) |
| **WM-Tool Audit**: Current Agents Fail to Leverage World Model as Tool for Foresight | ACL 2026 | 2026.01 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2601.03905) |
| Probing the effectiveness of World Models for Spatial Reasoning through Test-time Scaling | arXiv | 2025.12 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2512.05809) |
| **World-in-World**: World Models in a Closed-Loop World | ICLR 2026 | 2025.10 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2510.18135) |
| Planning with Unified Multimodal Models | arXiv | 2025.09 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2509.23014) |
| Do Vision-Language Models Have Internal World Models? Towards an Atomic Evaluation | ACL 2025 | 2025.06 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2506.21876) |
| **ViMo**: A Generative Visual GUI World Model for App Agents | ICLR 2026 | 2025.04 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2504.13936) |
| Empowering Multimodal Large Language Model as A Small Rule-Abiding World Simulator | IEEE ISI 2025 | 2025 | <kbd>External</kbd> Benchmarks | [DOI](https://doi.org/10.1109/isi65680.2025.11201203) |
| **VLMPC**: Vision-Language Model Predictive Control for Robotic Manipulation | RSS 2024 | 2024.07 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2407.09829) |
| **MineDreamer**: Learning to Follow Instructions via Chain-of-Imagination for Simulated-World Control | arXiv | 2024.03 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2403.12037) |
| **VLP**: Video Language Planning | ICLR 2024 | 2023.10 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2310.10625) |
| Compositional Foundation Models for Hierarchical Planning | NeurIPS 2023 | 2023.09 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2309.08587) |

</details>

<a id="substrate-3d-active-view-physics"></a>

### 1.8 3D / Active-View / Physics (14 (+1))

*Controllable 3D scene renders, novel-viewpoint synthesis, BEV maps, and physics engines.*

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{WorldRUA: Zero-Shot Robot-Use Agents}}$ $\color{#656d76}{\textsf{with a Built-in World}}$ $\color{#656d76}{\textsf{Model}}$ | $\color{#656d76}{\textsf{arXiv}}$ | $\color{#656d76}{\textsf{2026.12}}$ | $\color{#656d76}{\textsf{Shared Loop / Embodied}}$ $\color{#656d76}{\textsf{/ VLN}}$ | [arXiv](https://arxiv.org/abs/2612.38306) |
| **Bri4Dge**: Bridging Agent Reasoning with World Model Prediction through 4D Point Steering | arXiv | 2026.12 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2612.19475) |
| **BodyHarness**: An Efficient Path Toward General-Purpose Humanoid Autonomy | arXiv | 2026.12 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2612.16041) |
| **HS-CVR**: Test-Time Scaling with World Models for Spatial Reasoning | arXiv | 2026.12 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2612.13006) |
| From Views to Worlds: Active Exploration over 3D Worlds for Vision-Language Models | NeurIPS 2026 | 2026.10 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2610.24676) |
| **ParallelWorld**: Test-Time Scaling for Agentic Embodied Reasoning | arXiv | 2026.08 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2608.22971) |

<details>
<summary><strong>View earlier 9 papers in 3D / Active-View / Physics</strong> (14 (+1) papers)</summary>

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| **LWDrive**: Layer-Wise World-Model-Guided Vision-Language Model Planning for Autonomous Driving | arXiv | 2026.06 | <kbd>Internalized</kbd> Driving | [arXiv](https://arxiv.org/abs/2606.29879) |
| **Astra-WM**: Thinking with Imagination: Agentic Visual Spatial Reasoning with World Simulators | NeurIPS 2026 | 2026.06 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2606.06476) |
| **WorldVLM**: Distilling World Model Imagination into VLMs for Dynamic Spatial Reasoning | ACM MM 2026 | 2026.04 | <kbd>Internalized</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2604.26934) |
| **WorldMAP**: Bootstrapping Vision-Language Navigation Trajectory Prediction with Generative World Models | arXiv | 2026.04 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2604.07957) |
| **VLM-DEWM**: Dynamic External World Model for Verifiable and Resilient Vision-Language Planning in Manufacturing | arXiv | 2026.02 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2602.15549) |
| **SpatialDreamer**: Incentivizing Spatial Reasoning via Active Mental Imagery | Findings CVPR 2026 | 2025.12 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2512.07733) |
| **SIMPACT**: Simulation-Enabled Action Planning using Vision-Language Models | CVPR 2026 | 2025.12 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2512.05955) |
| **MindJourney**: Test-Time Scaling with World Models for Spatial Reasoning | NeurIPS 2025 | 2025.07 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2507.12508) |
| **GenEx**: Generating an Explorable World | ICLR 2025 | 2024.11 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2411.11844) |

</details>

<a id="substrate-latent-visual-features"></a>

### 1.9 Latent & Visual Features (39 (+3))

*Continuous latent vectors, visual tokens, or compressed thought slots decoded into actions/values.*

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{Action-Risk Halting: Predicting What}}$ $\color{#656d76}{\textsf{Matters: Calibrated Action Risk}}$ $\color{#656d76}{\textsf{for Accepting Latent Forecasts}}$ $\color{#656d76}{\textsf{in Dynamic Robot Manipulation}}$ | $\color{#656d76}{\textsf{arXiv}}$ | $\color{#656d76}{\textsf{2026.12}}$ | $\color{#656d76}{\textsf{External / Embodied /}}$ $\color{#656d76}{\textsf{VLN}}$ | [arXiv](https://arxiv.org/abs/2612.38688) |
| $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{Cosmos-Latent-Policy: Video Foundation Model}}$ $\color{#656d76}{\textsf{is Action Policy Learner}}$ $\color{#656d76}{\textsf{in Latent Space}}$ | $\color{#656d76}{\textsf{arXiv}}$ | $\color{#656d76}{\textsf{2026.12}}$ | $\color{#656d76}{\textsf{Internalized / Embodied /}}$ $\color{#656d76}{\textsf{VLN}}$ | [arXiv](https://arxiv.org/abs/2612.23913) |
| $\color{#656d76}{\textsf{[Auto-Pending]}}$ $\color{#656d76}{\textsf{RoboPRM: Knowing How Far}}$ $\color{#656d76}{\textsf{Is Not Knowing Which}}$ $\color{#656d76}{\textsf{Way: Robotics Progress Ranking}}$ $\color{#656d76}{\textsf{Model for Test-Time Steering}}$ | $\color{#656d76}{\textsf{arXiv}}$ | $\color{#656d76}{\textsf{2026.12}}$ | $\color{#656d76}{\textsf{External / Embodied /}}$ $\color{#656d76}{\textsf{VLN}}$ | [arXiv](https://arxiv.org/abs/2612.23627) |
| **PLAR**: Look Ahead, Speak Once: Latent Reasoning Distilled from Privileged Solver Plans for Long-Horizon Visual Puzzles | arXiv | 2026.12 | <kbd>Internalized</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2612.15943) |
| From World Dynamics to Task Progress: Task-State World Models for Embodied Decision-Making | arXiv | 2026.12 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2612.03548) |
| **Social-JEPA / LID-Bench**: Imagine, Don't Narrate: The Generative Bottleneck in World Models of Interaction Dynamics | NeurIPS 2026 | 2026.12 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2612.01242) |

<details>
<summary><strong>View earlier 36 papers in Latent & Visual Features</strong> (39 (+3) papers)</summary>

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| **ForeSay**: Reading World-Model Predictions with Language | arXiv | 2026.11 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2611.41120) |
| **AWAM-0**: Agentic World Action Model for Embodied Intelligence | arXiv | 2026.11 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2611.39553) |
| **ActField**: Learning Action Effects as Continuous-Time Latent Dynamics | arXiv | 2026.11 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2611.30659) |
| Seeing Together, Acting Apart: Shared Environmental Understanding for Multi-Robot Navigation | NeurIPS 2026 | 2026.11 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2611.30310) |
| **Verify2Act**: Critic-Guided Latent World Models for Verifying Language-Conditioned Manipulation Plans | arXiv | 2026.11 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2611.25243) |
| **WorldMind**: Test-Time Scaling for Visual Spatial Reasoning Through Latent World Simulation | arXiv | 2026.11 | <kbd>External</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2611.10151) |
| Toward the Era of Agentic Embodied Intelligence | arXiv | 2026.11 | <kbd>Internalized</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2611.09124) |
| Vision-Language Agents Can Learn in Their Own Latent Worlds | arXiv | 2026.10 | <kbd>Internalized</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2610.36925) |
| **LAMB**: Latent Multi-Hypothesis Beliefs for Long-Horizon Large Language Agents | arXiv | 2026.10 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2610.26955) |
| Latent World Action Model for GUI Agents | arXiv | 2026.10 | <kbd>Internalized</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2610.14228) |
| Right Screen, Wrong Transition: World Models as Verifiers for GUI Agents | arXiv | 2026.10 | <kbd>External</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2610.11942) |
| **CURIO**: Curiosity-Driven Test-Time Learning for Open-Ended Discovery | arXiv | 2026.10 | <kbd>Internalized</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2610.04851) |
| **EVOKE**: Eliciting World Knowledge in Agents for Transferable Decision-Making | arXiv | 2026.09 | <kbd>Internalized</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2609.38334) |
| Few-Shot Demonstrations Elicit the Use of In-Context World Representations in LLMs | arXiv | 2026.09 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2609.24352) |
| **WMLLM**: Self-Evolving Optimization Agents via Predict-Then-Act World Modeling | arXiv | 2026.09 | <kbd>Co-Evolution</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2609.01608) |
| **DreamGuard**: Efficient Runtime Guardrail for LLM Agents via Risk-Aware World Model | arXiv | 2026.08 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2608.05695) |
| **PASE**: Safe and Adaptive Cloud Healing: Verifying LLM-Generated Recovery Plans with a Neural-Symbolic World Model | IEEE IAECST 2025 | 2026.07 | <kbd>External</kbd> Code / Tools | [arXiv](https://arxiv.org/abs/2607.01595) |
| **FutureNav**: Unified World-Action Modeling for Vision-and-Language Navigation | arXiv | 2026.06 | <kbd>Internalized</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2606.30367) |
| **ReflectiChain**: Epistemic Grounding in LLM-Driven World Models for Supply Chain Resilience | arXiv | 2026.06 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2606.10359) |
| Autoregressive Diffusion World Models for Off-Policy Evaluation of LLM Agents | NeurIPS 2026 | 2026.06 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2606.05558) |
| **MIRAGE**: Mobile Agents with Implicit Reasoning and Generative World Models | arXiv | 2026.06 | <kbd>Internalized</kbd> Web / GUI | [arXiv](https://arxiv.org/abs/2606.04627) |
| **WM-Recovery**: A Close Look At World Model Recovery In Supervised Fine-Tuned LLM Planners | arXiv | 2026.06 | <kbd>Internalized</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2606.03685) |
| From Topology to Trajectory: LLM-Driven World Models for Supply Chain Resilience | arXiv | 2026.04 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2604.11041) |
| Do LLMs Build Spatial World Models? Evidence from Grid-World Maze Tasks | arXiv | 2026.04 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2604.10690) |
| Coupling Macro Dynamics and Micro States for Long-Horizon Social Simulation | arXiv | 2026.04 | <kbd>External</kbd> Social / User | [arXiv](https://arxiv.org/abs/2604.05516) |
| **MindDrive**: An All-in-One Framework Bridging World Models and Vision-Language Model for End-to-End Autonomous Driving | arXiv | 2025.12 | <kbd>Co-Evolution</kbd> Driving | [arXiv](https://arxiv.org/abs/2512.04441) |
| **NavForesee**: A Unified Vision-Language World Model for Hierarchical Planning and Dual-Horizon Navigation Prediction | CVPR 2026 | 2025.12 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2512.01550) |
| **Thinking by Doing**: Building Efficient World Model Reasoning in LLMs via Multi-turn Interaction | arXiv | 2025.11 | <kbd>Internalized</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2511.23476) |
| **UNeMo**: Collaborative Visual-Language Reasoning and Navigation via a Multimodal World Model | AAAI 2026 | 2025.11 | <kbd>Internalized</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2511.18845) |
| **Dream to Recall**: Imagination-Guided Experience Retrieval for Memory-Persistent Vision-and-Language Navigation | IEEE Trans. Pattern Anal. Mach. Intell. 2025 | 2025.10 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2510.08553) |
| Fact-Augmented Lookahead Planning for LLM Agents | AISTATS 2025 | 2025.06 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2506.09171) |
| **SCOPE**: Broaden your SCOPE! Efficient Multi-turn Conversation Planning for LLMs with Semantic Space | ICLR 2025 | 2025.03 | <kbd>Shared Loop</kbd> Social / User | [arXiv](https://arxiv.org/abs/2503.11586) |
| **EvolvingAgent**: Curriculum Self-evolving Agent with Continual World Model for Long-Horizon Tasks | arXiv | 2025.02 | <kbd>Co-Evolution</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2502.05907) |
| Language Agents Meet Causality -- Bridging LLMs and Causal World Models | ICLR 2025 | 2024.10 | <kbd>External</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2410.19923) |
| The Embodied World Model Based on LLM with Visual Information and Prediction-Oriented Prompts | arXiv | 2024.06 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2406.00765) |
| **WorldGPT**: Empowering LLM as Multimodal World Model | ACM MM 2024 | 2024.04 | <kbd>External</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2404.18202) |

</details>

<a id="substrate-prompt-only-implicit-probes"></a>

### 1.10 Prompt-Only Implicit Probes (5)

*Diagnostic studies probing innate transition priors inside unmodified prompted LLMs.*

| Paper | Venue | Date | Coupling / Domain | Link |
| :--- | :--- | :---: | :--- | :---: |
| **WorldAA**: A Unified Framework for World Model Evaluation and Capability Analysis | arXiv | 2026.12 | <kbd>Shared Loop</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2612.13258) |
| **Embodied GPT-5.1**: Evidence of a World Model? | CROS 2026 | 2026.07 | <kbd>Shared Loop</kbd> Embodied / VLN | [arXiv](https://arxiv.org/abs/2607.23899) |
| What Do LLM Agents Know About Their World? Task2Quiz: A Paradigm for Studying Environment Understanding | arXiv | 2026.01 | <kbd>Shared Loop</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2601.09503) |
| **CityBench**: Evaluating the Capabilities of Large Language Models for Urban Tasks | ACM SIGKDD 2024 | 2024.06 | <kbd>Shared Loop</kbd> Benchmarks | [arXiv](https://arxiv.org/abs/2406.13945) |
| Can Large Language Models Play Text Games Well? Current State-of-the-Art and Open Questions | arXiv | 2023.04 | <kbd>Shared Loop</kbd> Games / Plan. | [arXiv](https://arxiv.org/abs/2304.02868) |

## 2. Coupling Topologies (Axis II)

How world model `M_phi` and policy `pi_theta` bind during training and inference. Browse all paper listings with summaries in **[docs/by_coupling.md](docs/by_coupling.md)**.

| Coupling Topology | Binding | Test-Time WM Cost | Papers | Full List |
| :--- | :---: | :--- | :---: | :---: |
| **Decoupled External Engine** | `φ ∩ θ = ∅` | External call / sim. latency | 287 (+4) | [View](docs/by_coupling.md#decoupled-external-engine) |
| **Shared-Backbone Loop** | `φ = θ` | High (in-context tokens) | 102 (+2) | [View](docs/by_coupling.md#shared-backbone-loop) |
| **Deployment-Free Internalized** | `φ → θ` | Zero extra WM calls | 50 (+3) | [View](docs/by_coupling.md#deployment-free-internalized) |
| **Hybrid / Co-Evolution** | `φ ↔ θ (iter./hyb.)` | Adaptive / gated | 21 | [View](docs/by_coupling.md#hybrid-co-evolution) |

## 3. Agent Consumption Roles (Axis III)

Multi-label classification of the **388 audited method systems** (+ 9 auto-pending) by which agent computation predictions rewrite. Browse full listings in **[docs/by_consumption.md](docs/by_consumption.md)**.

| Consumption Pathway | Active Systems | What Predictions Rewrite | Full List |
| :--- | :---: | :--- | :---: |
| **Epistemic Grounding & Retrieval** | 76 (+1) | Tracks hidden state beliefs (`H = 0`), Theory-of-Mind user intent, or forecast keys for memory retrieval. | [View](docs/by_consumption.md#epistemic-grounding-and-retrieval) |
| **Deliberative Foresight & Search** | 255 (+6) | Evaluates candidate actions via lookahead rollouts, tree search (MCTS/MPC), value ranking, or VoC gating. | [View](docs/by_consumption.md#deliberative-foresight-and-search) |
| **Safety Guardrails & Recovery** | 65 (+4) | Pre-commit risk vetting, hard policy vetoes, probabilistic runtime monitors, and post-execution error recovery. | [View](docs/by_consumption.md#safety-guardrails-and-recovery) |
| **Training, Surrogate RL & Co-Evolution** | 163 (+4) | Synthesizes trajectories, serves as a resettable RL sandbox, provides rewards, or internalizes dynamics into weights. | [View](docs/by_consumption.md#training-surrogate-rl-and-co-evolution) |

## 4. Interactive World Domains

Browse all **460 audited papers** (+ 9 auto-pending) grouped by application domain in **[docs/by_domain.md](docs/by_domain.md)**.

| Macro Regime | Domain | Papers | Trained<sup>&#42;</sup> | `V / I / S` | Full List |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Digital & Software-Mediated Worlds | **Web / GUI / OS** | 50 | 30 (60%) | ◐ / ◐ / ◐ | [View](docs/by_domain.md#web-gui-os) |
| Digital & Software-Mediated Worlds | **Code / SWE / Tools** | 50 (+1) | 22 (44%) | ● / ◐ / – | [View](docs/by_domain.md#code-swe-tools) |
| Digital & Software-Mediated Worlds | **Games & Long-Horizon Planning** | 84 | 34 (40%) | ● / – / ◐ | [View](docs/by_domain.md#games-long-horizon-planning) |
| Physical & Embodied Worlds | **Embodied Robotics & VLN** | 97 (+6) | 53 (55%) | – / ● / ● | [View](docs/by_domain.md#embodied-robotics-vln) |
| Physical & Embodied Worlds | **Autonomous Driving** | 6 (+2) | 5 (83%) | – / ● / ● | [View](docs/by_domain.md#autonomous-driving) |
| Social, Interactive-User & Scientific Worlds | **Social & User Simulation** | 55 | 24 (44%) | – / ◐ / ● | [View](docs/by_domain.md#social-user-simulation) |
| Social, Interactive-User & Scientific Worlds | **Scientific & Clinical** | 22 | 7 (32%) | ◐ / ◐† / ● | [View](docs/by_domain.md#scientific-clinical) |
| General Benchmarks & Cross-Domain | **General Benchmarks & Cross-Domain** | 96 | 43 (45%) | mixed | [View](docs/by_domain.md#general-benchmarks-cross-domain) |

<sub><sup>&#42;</sup>Within-row trained-WM share strictly reflects the full-text audited core (`(+k)` = auto-pending). `V / I / S` = Verifiability / Irreversibility / Stochasticity (`●` high, `◐` moderate, `–` low; <sup>†</sup>clinical/wet-lab irreversible, offline ML routing reversible).</sub>

<a id="5-evaluation-and-benchmarks"></a>

## 5. Evaluation and Benchmarks

Latest 10 of **72 dedicated evaluation & probing studies** (testing open-loop fidelity, consumer utilization, compute-matched utility, and OOD transfer). See the full list in **[docs/by_consumption.md](docs/by_consumption.md#evaluation-benchmarks-and-probes)** and failure/rigor audits in **[docs/survey_analysis.md](docs/survey_analysis.md)**.

| Benchmark / Audit | Venue | Date | Eval Role | Link |
| :--- | :--- | :---: | :--- | :---: |
| **4DCodeArena**: Benchmarking Coding Agents for Executable 4D World Modeling | arXiv | 2026.12 | Intrinsic Probe | [arXiv](https://arxiv.org/abs/2612.22564) |
| **DASHWORLD**: Benchmarking Visual World Modeling on Dashboards | arXiv | 2026.12 | Intrinsic Probe | [arXiv](https://arxiv.org/abs/2612.17885) |
| **WorldAA**: A Unified Framework for World Model Evaluation and Capability Analysis | arXiv | 2026.12 | WM-as-Testbed | [arXiv](https://arxiv.org/abs/2612.13258) |
| **The Idea Gap**: Why Open LLM Agents Fail New Environments | arXiv | 2026.12 | Safety / Failure Audit | [arXiv](https://arxiv.org/abs/2612.08999) |
| **CONMAN**: Steering LLM Agent Actions via Contrastive World Model Manipulation | arXiv | 2026.12 | Closed-Loop Utility | [arXiv](https://arxiv.org/abs/2612.03051) |
| Macro Control and Capability Evaluation of Black-Box World Models: A Two-Regime Framework for LLM-Agent Markets | arXiv | 2026.11 | Intrinsic Probe | [arXiv](https://arxiv.org/abs/2611.19311) |
| Large language models as oncology world models | arXiv | 2026.11 | Intrinsic Probe | [arXiv](https://arxiv.org/abs/2611.18994) |
| **POSG-Eval**: Evaluating LLM-Generated World Models for Neuro-Symbolic Reasoning | arXiv | 2026.11 | Intrinsic Probe | [arXiv](https://arxiv.org/abs/2611.14419) |
| **RAG-PJ**: Computer-Use Agents Gain Little Benefit from a World Model When Conditioned on Tutorials | arXiv | 2026.11 | Closed-Loop Utility | [arXiv](https://arxiv.org/abs/2611.04073) |
| Can You Predict the Next Mind in the Symphony? Toward Multi-Turn Multi-Party Mental World Modeling | arXiv | 2026.11 | Intrinsic Probe | [arXiv](https://arxiv.org/abs/2611.02988) |

## 6. Related Surveys

Structured 10-column coverage comparison (generated from [`data/surveys.json`](data/surveys.json)).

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

---

<a id="data-analysis-and-multi-axis-views"></a>

## Data, Analysis & Multi-Axis Views

| Resource | Description |
| :--- | :--- |
| **[Interactive Web Explorer](https://tongji-cac-lab.github.io/Awesome-World-Models-for-LLM-Agents/)** (`docs/index.html`) | Search full summaries, filter across all axes/domains/years, copy BibTeX |
| **[`data/papers.json`](data/papers.json)** ([schema](data/schema.json)) | Machine-readable living list of 460 full-text verified (+ 9 auto-pending) papers with 3-axis labels & summaries |
| **[`data/transfer_audit_151.json`](data/transfer_audit_151.json)** | 151 deduplicated mechanism configurations (618 placements, 28 families; `N = 460` full-text audited corpus) |
| **[`data/surveys.json`](data/surveys.json)** | Structured related-surveys comparison table |
| **[`docs/survey_analysis.md`](docs/survey_analysis.md)** | Taxonomy diagram, 4-check rigor audit, 5 failure regimes, and transfer analysis |
| **[`docs/taxonomy.md`](docs/taxonomy.md)** | Formal POMDP definitions, inclusion criteria, equations, and 6 open frontiers |
| **[`docs/by_domain.md`](docs/by_domain.md)** | Full 460 (+9)-paper tables with summaries grouped by application domain |
| **[`docs/by_coupling.md`](docs/by_coupling.md)** | Full 460 (+9)-paper tables with summaries grouped by coupling topology |
| **[`docs/by_consumption.md`](docs/by_consumption.md)** | Multi-label method pathways (388 (+9)) + 72 dedicated evaluation studies |

<a id="contributing-and-auto-update"></a>

## Contributing & Auto-Update

Contributions of new empirical papers, missing links, or peer-reviewed venue updates are warmly welcome:

- **No-Code Submission:** Open a [Paper Submission Issue](.github/ISSUE_TEMPLATE/submit-paper.yml).
- **Pull Request:** Add one entry to [`data/papers.json`](data/papers.json), then run `python -X utf8 scripts/build_readme.py` and `python -X utf8 scripts/validate_data.py`. See **[CONTRIBUTING.md](CONTRIBUTING.md)**.
- **Daily LLM Paper Radar (09:00 BJT):** Powered by [`scripts/llm_paper_triage.py`](scripts/llm_paper_triage.py) + [`.github/workflows/paper-radar-daily.yml`](.github/workflows/paper-radar-daily.yml), auto-syncing validated new papers directly to `main` pinned at the top of each list in muted gray (`[Auto-Pending]`) until maintainer full-text verification (architecture: [docs/auto_update_architecture.md](docs/auto_update_architecture.md)).

## Star History

<a href="https://www.star-history.com/#Tongji-CAC-Lab/Awesome-World-Models-for-LLM-Agents&Date">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Tongji-CAC-Lab/Awesome-World-Models-for-LLM-Agents&type=Date&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Tongji-CAC-Lab/Awesome-World-Models-for-LLM-Agents&type=Date" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=Tongji-CAC-Lab/Awesome-World-Models-for-LLM-Agents&type=Date" width="85%" />
 </picture>
</a>

---

<div align="center">
Released under the <a href="LICENSE">MIT License</a> | Generated deterministically from <code>data/papers.json</code>
</div>
