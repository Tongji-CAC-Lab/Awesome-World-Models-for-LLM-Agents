#!/usr/bin/env python3
"""Reproducible corpus ingestion script for Awesome-World-Models-for-LLM-Agents.

Builds data/papers.json from the verified 460-paper empirical corpus underlying:
  "World Models in LLM-Based Agents: Substrates, Coupling, Consumption, and Evidence"
  (Yishuo Li, Qi Zhang*, Cong Wang, Liang Hu, Yunfan Ren, Lei Zhu, Heng Tao Shen — Tongji University).

Every record is sourced directly from verified audit snapshots, metadata
archives, and the manuscript's draft_references.bib. Zero synthetic papers.
Override default input locations via CLI flags or WM_* environment variables.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent

DEFAULT_SNAPSHOT = Path(os.environ.get("WM_SNAPSHOT_PATH", "./inputs/workflow_reading_snapshot.json"))
DEFAULT_LIBRARY = Path(os.environ.get("WM_LIBRARY_PATH", "./inputs/workflow_library_snapshot.json"))
DEFAULT_AUDIT = Path(os.environ.get("WM_AUDIT_PATH", "./inputs/all_audit_v3.json"))
DEFAULT_BIB = Path(os.environ.get("WM_BIB_PATH", "./inputs/draft_references.bib"))
DEFAULT_METADATA = Path(os.environ.get("WM_METADATA_PATH", "./inputs/papers_metadata.json"))
DEFAULT_OUT = REPO_ROOT / "data" / "papers.json"

CORPUS_CUTOFF = "2026-12-16"

# Verified split of full_observation (106) into:
# - Pixel / Video Rollouts (33)
# - 3D / Active-View / Physics (14)
# - Natural Language & DOM Observations (59)
# Total visual/3D = 47; total NL/DOM = 59 (plus 39 Latent = 86 non-text).
PIXEL_VIDEO_IDS = {
    "arxiv:2309.08587",  # Compositional Foundation Models for Hierarchical Planning
    "arxiv:2310.10625",  # Video Language Planning
    "arxiv:2403.12037",  # MineDreamer
    "arxiv:2407.09829",  # VLMPC
    "arxiv:2504.13936",  # ViMo
    "arxiv:2506.21876",  # WM-ABench (eval)
    "arxiv:2509.23014",  # Planning with Unified Multimodal Models
    "arxiv:2510.18135",  # World-in-World (eval)
    "arxiv:2512.05809",  # Probing WM for Spatial Reasoning / ViSA (eval)
    "arxiv:2601.03905",  # Current Agents Fail to Leverage WM as Tool (eval)
    "arxiv:2602.17365",  # Computer-Using World Model
    "arxiv:2603.16860",  # DreamPlan
    "arxiv:2605.10347",  # How Mobile World Model Guides GUI Agents?
    "arxiv:2607.24112",  # STP: Scaling GUI Agents with Visual State Transitions
    "arxiv:2609.00048",  # GUI-CC (eval)
    "arxiv:2609.03153",  # VeriPhy (eval)
    "arxiv:2609.08342",  # VeriScene
    "arxiv:2610.01215",  # AutoGUIWorld
    "arxiv:2610.05861",  # Imagine to Act / Infinite-Dreamer
    "arxiv:2610.21910",  # CoWorld Reasoner
    "arxiv:2610.23334",  # LAW
    "arxiv:2610.26845",  # Train An Imaginative Agent / Agima
    "doi:10.1109/isi65680.2025.11201203",  # MLLM as Small Rule-Abiding World Simulator (eval)
    "arxiv:2610.25959",  # EmbodiedWorld-200K (EWA, NeurIPS 2026 D&B)
    "arxiv:2611.04073",  # RAG-PJ (eval: oracle visual rollouts)
    "arxiv:2611.38268",  # PAN 2
    "arxiv:2612.01211",  # FaB-Fly
    "arxiv:2612.02446",  # WASD
    "arxiv:2612.17885",  # DashWorld (eval)
    "arxiv:2612.15277",  # Steer-S1
    "arxiv:2612.17071",  # DriveVerse
    "arxiv:2612.19032",  # VTA
    "arxiv:2612.19314",  # Robotic Reward-R1
}

SPATIAL_3D_PHYSICS_IDS = {
    "arxiv:2411.11844",  # GenEx
    "arxiv:2507.12508",  # MindJourney
    "arxiv:2512.05955",  # SIMPACT
    "arxiv:2512.07733",  # SpatialDreamer
    "arxiv:2602.15549",  # VLM-DEWM
    "arxiv:2604.07957",  # WorldMAP
    "arxiv:2606.06476",  # Thinking with Imagination / Astra-WM
    "arxiv:2606.29879",  # LWDrive
    "arxiv:2608.22971",  # ParallelWorld
    "arxiv:2610.24676",  # From Views to Worlds
    "arxiv:2604.26934",  # WorldVLM (ACM MM 2026)
    "arxiv:2612.13006",  # HS-CVR
    "arxiv:2612.19475",  # Bri4Dge
    "arxiv:2612.16041",  # BodyHarness
}

# Evaluation/probing studies whose substrate is video/visual but are diagnostic benchmarks
# rather than new non-text WM method architectures (excluded from the conservative method tag).
NONTEXT_BENCHMARK_EXCLUDE_IDS = {
    "arxiv:2510.18135",  # World-in-World (closed-loop evaluation benchmark)
    "arxiv:2512.05809",  # Probing the effectiveness of World Models for Spatial Reasoning
}

# Verified visual/embodied/GUI latent method systems.
# Together with mapped method systems in PIXEL_VIDEO_IDS | SPATIAL_3D_PHYSICS_IDS,
# these form the 57 conservative full-text verified non-text method studies (within 86 total non-text studies).
LATENT_VISUAL_NONTEXT_IDS = {
    "arxiv:2404.18202",  # WorldGPT
    "arxiv:2406.00765",  # Embodied WM with Visual Information
    "arxiv:2510.08553",  # Dream to Recall (VLN)
    "arxiv:2511.18845",  # UNeMo (VLN)
    "arxiv:2512.01550",  # NavForesee (VLN)
    "arxiv:2512.04441",  # MindDrive (Autonomous Driving)
    "arxiv:2606.04627",  # MIRAGE (GUI visual latent slots)
    "arxiv:2606.30367",  # FutureNav (VLN)
    "arxiv:2610.14228",  # Latent World Action Model for GUI Agents
    "arxiv:2610.36925",  # DWELL
    "arxiv:2611.09124",  # A2-MEAS / A2-WLA
    "arxiv:2611.10151",  # WorldMind
    "arxiv:2611.25243",  # Verify2Act
    "arxiv:2611.30310",  # SEER
    "arxiv:2611.30659",  # ActField
    "arxiv:2611.39553",  # AWAM-0
    "arxiv:2611.41120",  # ForeSay
    "arxiv:2612.03548",  # W2P
    "arxiv:2612.15943",  # PLAR (visual puzzle latent WM)
}

# Curated flagship entries directly aligned with Tables 2-6 of the manuscript.
FLAGSHIP_OVERRIDES: dict[str, dict[str, Any]] = {
    "arxiv:2305.14992": {
        "short_name": "RAP",
        "flagship": True,
        "axis2_coupling": "Shared-Backbone Loop",
        "summary": "Repurposes an LLM as both reasoning agent and textual world model inside Monte Carlo Tree Search for multi-step planning.",
    },
    "arxiv:2306.17840": {
        "short_name": "Statler",
        "flagship": True,
        "axis2_coupling": "Shared-Backbone Loop",
        "summary": "Maintains an explicit structured JSON world-state memory via paired reader and writer LLM prompts for long-horizon embodied manipulation.",
    },
    "arxiv:2305.14909": {
        "short_name": "LLM+PDDL",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Uses pretrained LLMs to synthesize and iteratively repair executable PDDL domain models paired with classical planners.",
    },
    "arxiv:2305.14879": {
        "short_name": "ByteSized32",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Benchmarks LLM synthesis of executable Python text-game simulators from natural-language task specifications.",
    },
    "arxiv:2310.10625": {
        "short_name": "VLP",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Couples a text-to-video dynamics model with VLM policy and value scoring for long-horizon robotic visual tree search.",
    },
    "arxiv:2402.12275": {
        "short_name": "WorldCoder",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Synthesizes and iteratively repairs executable Python world models from environment interactions for exact model-based planning.",
    },
    "arxiv:2407.09829": {
        "short_name": "VLMPC",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Pairs a VLM planner with a decoupled action-conditioned video prediction engine for receding-horizon robotic manipulation.",
    },
    "arxiv:2410.13232": {
        "short_name": "WMA",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Trains a transition-focused textual state-delta world model to score candidate web actions without regenerating static page context.",
    },
    "arxiv:2411.06559": {
        "short_name": "WebDreamer",
        "flagship": True,
        "axis2_coupling": "Shared-Backbone Loop",
        "summary": "Uses an LLM to simulate short natural-language next-page rollouts and value-rank candidate web actions before live execution.",
    },
    "arxiv:2411.11844": {
        "short_name": "GenEx",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Generates 360-degree explorable panoramic video worlds queried by embodied VLM agents for mental lookahead in unseen scenes.",
    },
    "arxiv:2410.09252": {
        "short_name": "DAVIS",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Grounds an LLM planning agent in a persistent knowledge-graph world model supporting structured inner-monologue state queries.",
    },
    "arxiv:2504.13936": {
        "short_name": "ViMo",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Predicts next visual GUI screens in image space with symbolic text placeholders to guide mobile app agents before committing actions.",
    },
    "arxiv:2504.21024": {
        "short_name": "WebEvolver",
        "flagship": True,
        "axis2_coupling": "Hybrid / Co-Evolution",
        "summary": "Alternates live web exploration with co-evolving LLM world-model simulation to expand out-of-distribution training support.",
    },
    "arxiv:2505.10819": {
        "short_name": "PoE-World",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Composes LLM-synthesized programmatic experts as a Product-of-Experts world model for fast, interpretable model-based planning.",
    },
    "arxiv:2507.12508": {
        "short_name": "MindJourney",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Scales VLM spatial reasoning at test time by actively rendering novel 3D viewpoints through an external controllable world engine.",
    },
    "arxiv:2508.00500": {
        "short_name": "ProbGuard",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Monitors LLM agent trajectories via a discrete-time Markov chain world model providing probabilistic PCTL safety bounds before execution.",
    },
    "arxiv:2510.14969": {
        "short_name": "UI-Simulator",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Turns LLMs into scalable, evolving digital-world simulators for training and evaluating interactive UI agents offline.",
    },
    "arxiv:2510.18135": {
        "short_name": "World-in-World",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Closed-loop embodied benchmark demonstrating that open-loop video fidelity decouples from downstream VLM control success.",
    },
    "arxiv:2511.03773": {
        "short_name": "DreamGym",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Synthesizes scalable reasoning-grounded experience rollouts in a unified world simulator to train RL agents with lower live-env cost.",
    },
    "arxiv:2511.14780": {
        "short_name": "Ask WhAI",
        "flagship": True,
        "axis2_coupling": "Shared-Backbone Loop",
        "summary": "Probes epistemic belief formation and perspective tracking in role-primed LLM agents across partially observable scenarios.",
    },
    "arxiv:2512.04441": {
        "short_name": "MindDrive",
        "flagship": True,
        "axis2_coupling": "Hybrid / Co-Evolution",
        "summary": "Bridges latent driving world models with vision-language planning in a unified autonomous driving control loop.",
    },
    "arxiv:2512.05955": {
        "short_name": "SIMPACT",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Couples a VLM action planner with an external 3D physics simulator to evaluate physical feasibility and contact dynamics prior to actuation.",
    },
    "arxiv:2512.18832": {
        "short_name": "Word-to-World",
        "flagship": True,
        "axis2_coupling": "Deployment-Free Internalized",
        "summary": "Evaluates SFT text-game LLMs as implicit world models across state prediction, action verification, and synthetic trajectory generation.",
    },
    "arxiv:2601.00930": {
        "short_name": "AlignUSER",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Builds human-aligned LLM user-simulator world models to evaluate and train interactive recommender agents.",
    },
    "arxiv:2601.03905": {
        "short_name": "WM-Tool Audit",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Shows across 9 frontier models that even oracle world-model lookahead can lower success when host agents cannot integrate branching forecasts.",
    },
    "arxiv:2602.01725": {
        "short_name": "SafePred",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Predicts policy-grounded UI state deltas and risk tags to veto irreversible or policy-violating computer-use actions before commitment.",
    },
    "arxiv:2602.03419": {
        "short_name": "SWE-World",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Replaces Docker execution with SFT software-engineering world models predicting test outputs and verdicts for scalable SWE agent training.",
    },
    "arxiv:2602.07055": {
        "short_name": "Theory of Space",
        "flagship": True,
        "axis2_coupling": "Shared-Backbone Loop",
        "summary": "Diagnoses whether foundation-model agents construct coherent spatial belief states under partial observability and active exploration.",
    },
    "arxiv:2602.10090": {
        "short_name": "AWM (Infinity)",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Synthesizes 1,000 executable SQLite/MCP agent world environments to train tool-use policies via GRPO surrogate reinforcement learning.",
    },
    "arxiv:2603.16860": {
        "short_name": "DreamPlan",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Uses an action-conditioned video diffusion world model as a surrogate environment for reinforcement fine-tuning of embodied VLM planners.",
    },
    "arxiv:2605.24517": {
        "short_name": "ECHO",
        "flagship": True,
        "axis2_coupling": "Deployment-Free Internalized",
        "summary": "Internalizes terminal dynamics into policy weights via free next-token prediction over environment responses during terminal agent training.",
    },
    "arxiv:2606.02372": {
        "short_name": "CoMAP",
        "flagship": True,
        "axis2_coupling": "Hybrid / Co-Evolution",
        "summary": "Co-evolves a textual world model and agent policy so one-step draft action forecasts guide future-aware execution.",
    },
    "arxiv:2606.02388": {
        "short_name": "PaW",
        "flagship": True,
        "axis2_coupling": "Deployment-Free Internalized",
        "summary": "Co-trains policy and next-observation world modeling on shared on-policy RL rollouts for zero explicit world-model calls at test time.",
    },
    "arxiv:2606.03685": {
        "short_name": "WM-Recovery",
        "flagship": True,
        "axis2_coupling": "Deployment-Free Internalized",
        "summary": "Probes SFT LLM planners showing linearly readable internal state predicates can still fail to prevent out-of-distribution planning collapse.",
    },
    "arxiv:2606.04627": {
        "short_name": "MIRAGE",
        "flagship": True,
        "axis2_coupling": "Deployment-Free Internalized",
        "summary": "Compresses GUI foresight into compact visual latent slots via two-stage SFT, lifting AndroidWorld success while cutting test-time tokens.",
    },
    "arxiv:2606.06476": {
        "short_name": "Astra-WM",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Trains a camera-conditioned 3D novel-view world model inside an agentic visual-spatial reasoning and exploration loop.",
    },
    "arxiv:2606.25421": {
        "short_name": "AAWM",
        "flagship": True,
        "axis2_coupling": "Deployment-Free Internalized",
        "summary": "Internalizes agent-authored transition knowledge during training so policies gain foresight benefits without runtime lookahead overhead.",
    },
    "arxiv:2606.30367": {
        "short_name": "FutureNav",
        "flagship": True,
        "axis2_coupling": "Deployment-Free Internalized",
        "summary": "Unifies latent visual future prediction and action decoding in a shared vision-language navigation model.",
    },
    "arxiv:2606.30639": {
        "short_name": "WorldEvolver",
        "flagship": True,
        "axis2_coupling": "Hybrid / Co-Evolution",
        "summary": "Evolves episodic and semantic rule memories online for a frozen LLM world model with value-of-computation gated lookahead.",
    },
    "arxiv:2607.14169": {
        "short_name": "Play-Adequacy",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Demonstrates across 4,800 game evaluations that code world models with 100% single-step transition accuracy can still lose interactive play.",
    },
    "arxiv:2607.24112": {
        "short_name": "STP",
        "flagship": True,
        "axis2_coupling": "Deployment-Free Internalized",
        "summary": "Continually pretrains unified multimodal GUI agents on visual state-transition triples (s_t, a_t, s_{t+1}) for deployment-free internalization.",
    },
    "arxiv:2608.05695": {
        "short_name": "DreamGuard",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Provides low-latency runtime safety guardrails for tool-using LLM agents using a risk-aware latent world model.",
    },
    "arxiv:2608.06197": {
        "short_name": "EnvACE",
        "flagship": True,
        "axis2_coupling": "Deployment-Free Internalized",
        "summary": "Internalizes tool environment dynamics via alternating ACT and REHEARSE self-simulation inside agentic RL.",
    },
    "arxiv:2608.27225": {
        "short_name": "STEP",
        "flagship": True,
        "axis2_coupling": "Shared-Backbone Loop",
        "summary": "Maintains structured multimodal task-state estimates to guide long-horizon agent planning and error recovery.",
    },
    "arxiv:2608.30067": {
        "short_name": "WM-Policy SVD",
        "flagship": True,
        "axis2_coupling": "Deployment-Free Internalized",
        "summary": "Spectrally dissects weight deltas from world-model RL and policy RL, exposing representational-behavioral interference in internalized agents.",
    },
    "arxiv:2609.00048": {
        "short_name": "GUI-CC",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Benchmarks multi-step contextual consistency of HTML-code and pixel-image GUI world models operating as interactive agent testbeds.",
    },
    "arxiv:2609.00455": {
        "short_name": "BB-WM",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Maintains an explicit Bayesian belief posterior over hidden environment states injected into frozen LLM contexts to ground planning.",
    },
    "arxiv:2609.02885": {
        "short_name": "Discriminative WM",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Trains GRPO discriminative state-matching web world models achieving 80.8% accuracy and outperforming generative lookahead in Best-of-N.",
    },
    "arxiv:2609.19315": {
        "short_name": "GAVEL",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Constructs verified symbolic graph world models supporting efficient, constraint-checked long-horizon LLM planning.",
    },
    "arxiv:2610.06637": {
        "short_name": "latent-SR",
        "flagship": True,
        "axis2_coupling": "Shared-Backbone Loop",
        "summary": "Predicts sparse textual state deltas via structured reasoning, revealing severe recursive rollout decay compared to single-step replay.",
    },
    "arxiv:2610.26845": {
        "short_name": "Agima",
        "flagship": True,
        "axis2_coupling": "Hybrid / Co-Evolution",
        "summary": "Jointly trains multimodal visual imagination and agentic decision making in a co-evolving closed loop.",
    },
    "doi:10.1109/ro-man72286.2026.11714809": {
        "short_name": "PRISM",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Maintains a training-free external Bayesian object-location belief paired with low-confidence pick gating to cut illegal embodied actions.",
    },
    "doi:10.1145/3847352.3848097": {
        "short_name": "False Prophets",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Audits terminal and text world models across 700 Docker scripts, exposing optimism bias (0.97 clean-exit vs. 0.31 failing-path accuracy).",
    },
    "doi:10.65109/bbrh3447": {
        "short_name": "MENSA",
        "flagship": True,
        "axis2_coupling": "Shared-Backbone Loop",
        "summary": "Generates short 3-step natural-language forecasts used not for tree search, but as retrieval query keys over past trajectory memory.",
    },
    "arxiv:2604.26934": {
        "short_name": "WorldVLM",
        "flagship": True,
        "axis2_coupling": "Deployment-Free Internalized",
        "summary": "Distills bidirectional spatial imagination from generative 3D world models into VLM weights, outperforming test-time WM coupling with zero runtime calls.",
    },
    "arxiv:2610.33014": {
        "short_name": "Social-WM-EvalGap",
        "flagship": True,
        "axis2_coupling": "Shared-Backbone Loop",
        "summary": "Audits 113 social-interaction studies and 25 LLM social-WM papers, finding zero LLM works directly score held-out interventional human response forecasts.",
    },
    "arxiv:2610.40927": {
        "short_name": "AWM (Read-Grounded)",
        "flagship": True,
        "axis2_coupling": "Shared-Backbone Loop",
        "summary": "Reformulates next-observation simulation as multi-turn read-only evidence acquisition to enable safe test-time scaling without workspace replicas.",
    },
    "arxiv:2611.02815": {
        "short_name": "Predictive Guardrails Audit",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Exposes a prediction-to-action gap in predictive safety guardrails: corrupted forecasts can fake safety by collapsing completion while oracle sandboxes still leak risks.",
    },
    "arxiv:2611.04073": {
        "short_name": "RAG-PJ",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Demonstrates that tutorial-conditioned computer-use agents gain no significant benefit even from oracle QEMU VM visual rollouts due to judge-reasoning bottlenecks.",
    },
    "arxiv:2611.06544": {
        "short_name": "MKD2World",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Trains a Typed Spatial Markdown web world model queried on demand with an agent digest step, lifting Online-Mind2Web success from 22.94% to 37.61%.",
    },
    "arxiv:2611.10151": {
        "short_name": "WorldMind",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Scales VLM spatial reasoning at test time by exchanging aligned latent world-model transitions directly without pixel decoding, beating RGB rollout baselines by +8.3%.",
    },
    "arxiv:2611.14419": {
        "short_name": "POSG-Eval",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Shows 134/135 LLM-generated formal POSG world models pass mechanical executability yet average only 0.366 structural F1 against reference specifications.",
    },
    "arxiv:2611.25243": {
        "short_name": "Verify2Act",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Pairs VLM plan proposals with a DINOv2 flow-matching latent world model and dual-head critic, cutting reflective calls 30x while beating pixel-diffusion WMs.",
    },
    "arxiv:2611.35702": {
        "short_name": "PlaySmith",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Compiles visual gameplay into a self-constructed executable code world model for multi-step lookahead, speeding up play 15.4x with zero eval VLM tokens.",
    },
    "arxiv:2612.00802": {
        "short_name": "World Decision Model",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Maintains a Decision-Sufficient State sidecar world model for coding and computer-use risk auditing, achieving 91.03% macro AUROC across four agent cohorts.",
    },
    "arxiv:2612.03051": {
        "short_name": "CONMAN",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Demonstrates that 2% contrastive poisoning of outsourced world-model training data achieves 43.6-70.0% targeted action hijacking while preserving benign utility.",
    },
    "arxiv:2612.04946": {
        "short_name": "PreVision",
        "flagship": True,
        "axis2_coupling": "Deployment-Free Internalized",
        "summary": "Internalizes product-level outcome forecasting into coding agents, lifting SWE-MM by +10.4 pp with fewer tokens while external WMs collapse performance at 5.6x cost.",
    },
    "arxiv:2612.06157": {
        "short_name": "MedLean",
        "flagship": True,
        "axis2_coupling": "Decoupled External Engine",
        "summary": "Pairs clinical MLLMs with a Lean 4 and Z3 formal oncology safety world model (1,861 rules, 23 theorems), driving high-risk therapy releases to 0% at ~1 ms/case.",
    },
}

# Exact domain mapping matching Section 7 Table 8:
# Web/GUI/OS (47), Code/SWE/Tools (46), Games & Planning (81),
# Embodied & VLN (86), Autonomous Driving (5), Social & User (53),
# Scientific & Clinical (22), General Benchmarks & Cross-Domain (93). Sum = 433.
TASK_DOMAIN_MAP: dict[str, tuple[str, str]] = {
    "gui_computer_use": ("Digital & Software-Mediated Worlds", "Web / GUI / OS"),
    "web_navigation": ("Digital & Software-Mediated Worlds", "Web / GUI / OS"),
    "code_swe": ("Digital & Software-Mediated Worlds", "Code / SWE / Tools"),
    "tool_use_api": ("Digital & Software-Mediated Worlds", "Code / SWE / Tools"),
    "text_game_adventure": ("Digital & Software-Mediated Worlds", "Games & Long-Horizon Planning"),
    "long_horizon_planning": ("Digital & Software-Mediated Worlds", "Games & Long-Horizon Planning"),
    "embodied_general": ("Physical & Embodied Worlds", "Embodied Robotics & VLN"),
    "robot_manipulation": ("Physical & Embodied Worlds", "Embodied Robotics & VLN"),
    "robot_navigation_vln": ("Physical & Embodied Worlds", "Embodied Robotics & VLN"),
    "driving": ("Physical & Embodied Worlds", "Autonomous Driving"),
    "social_dialogue_multiagent": ("Social, Interactive-User & Scientific Worlds", "Social & User Simulation"),
    "finance_business": ("Social, Interactive-User & Scientific Worlds", "Social & User Simulation"),
    "education": ("Social, Interactive-User & Scientific Worlds", "Social & User Simulation"),
    "research_scientific": ("Social, Interactive-User & Scientific Worlds", "Scientific & Clinical"),
    "medical": ("Social, Interactive-User & Scientific Worlds", "Scientific & Clinical"),
    "general_benchmark": ("General Benchmarks & Cross-Domain", "General Benchmarks & Cross-Domain"),
    "other": ("General Benchmarks & Cross-Domain", "General Benchmarks & Cross-Domain"),
}


def norm_title(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (text or "").lower())


def clean_latex(text: str) -> str:
    s = re.sub(r"\s+", " ", (text or "").strip())
    s = s.replace("{", "").replace("}", "")
    s = s.replace("\\&", "&").replace("--", "-")
    return s.strip()


def parse_bibtex(bib_path: Path) -> list[dict[str, Any]]:
    if not bib_path.exists():
        return []
    raw_text = bib_path.read_text(encoding="utf-8")
    entries = []
    for block in re.split(r"\n(?=@\w+\{)", raw_text.strip()):
        m = re.match(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", block)
        if not m:
            continue
        etype, key = m.group(1), m.group(2)
        fields: dict[str, str] = {}
        for fm in re.finditer(
            r"(\w+)\s*=\s*(?:\{((?:[^{}]|\{[^{}]*\})*)\}|\"([^\"]*)\"|(\d+))",
            block,
            re.S,
        ):
            fk = fm.group(1).lower()
            fv = (
                fm.group(2)
                if fm.group(2) is not None
                else (fm.group(3) if fm.group(3) is not None else fm.group(4))
            )
            fields[fk] = clean_latex(fv)
        blob = " ".join(
            fields.get(k, "") for k in ("eprint", "journal", "howpublished", "note", "url")
        )
        arx_m = re.search(r"(\d{4}\.\d{4,5})", blob)
        entries.append(
            {
                "key": key,
                "type": etype,
                "title": fields.get("title", ""),
                "year": fields.get("year", ""),
                "venue_raw": fields.get("booktitle") or fields.get("journal") or "",
                "arxiv_id": arx_m.group(1) if arx_m else "",
                "doi": fields.get("doi", "").lower().strip(),
            }
        )
    return entries


def normalize_venue(meta_venue: dict[str, Any] | None, bib_entry: dict[str, Any] | None, year: int, pub_track: str) -> str:
    # Prefer clean venue abbreviations from peer-reviewed venues
    abbr_patterns = [
        (r"\bNeurIPS\b.*Workshop", "NeurIPS Workshop"),
        (r"\bNeurIPS\b|Neural Information Processing Systems", "NeurIPS"),
        (r"\bICLR\b|International Conference on Learning Representations", "ICLR"),
        (r"\bICML\b|International Conference on Machine Learning", "ICML"),
        (r"Findings.*EMNLP|EMNLP.*Findings", "Findings of EMNLP"),
        (r"Findings.*ACL|ACL.*Findings", "Findings of ACL"),
        (r"Findings.*AACL|IJCNLP-AACL", "Findings of AACL"),
        (r"\bEMNLP\b|Empirical Methods in Natural Language Processing", "EMNLP"),
        (r"\bEACL\b|European Chapter of the Association for Computational Linguistics", "EACL"),
        (r"\bNAACL\b|North American Chapter", "NAACL"),
        (r"\bACL\b|Association for Computational Linguistics", "ACL"),
        (r"\bAAAI\b", "AAAI"),
        (r"\bIJCAI\b", "IJCAI"),
        (r"\bCVPR\b", "CVPR"),
        (r"\bECCV\b", "ECCV"),
        (r"\bICCV\b", "ICCV"),
        (r"\bICRA\b", "ICRA"),
        (r"\bIROS\b", "IROS"),
        (r"\bCoRL\b|Conference on Robot Learning", "CoRL"),
        (r"\bRSS\b|Robotics: Science and Systems", "RSS"),
        (r"\bAAMAS\b|Autonomous Agents and Multiagent Systems", "AAMAS"),
        (r"\bCOLM\b|Conference on Language Modeling", "COLM"),
        (r"\bTMLR\b|Transactions on Machine Learning Research", "TMLR"),
        (r"\bACM Comput\. Surv\.|\bCSUR\b", "ACM CSUR"),
        (r"Pattern Analysis and Machine Intelligence|\bTPAMI\b", "IEEE TPAMI"),
        (r"\bRO-MAN\b|Robot and Human Interactive Communication", "IEEE RO-MAN"),
        (r"\bSIGIR\b", "SIGIR"),
        (r"\bSIGDIAL\b", "SIGDIAL"),
        (r"\bAISEC\b|Artificial Intelligence and Security", "ACM AISec"),
        (r"\bITSC\b", "IEEE ITSC"),
        (r"\bACM MM\b|ACM International Conference on Multimedia", "ACM MM"),
        (r"\bICMR\b", "ACM ICMR"),
        (r"\bWWW\b|Web Conference", "WWW"),
        (r"\bKDD\b", "KDD"),
        (r"\bASE\b|Automated Software Engineering", "ASE"),
        (r"\bICSE\b", "ICSE"),
        (r"\bCHI\b", "CHI"),
        (r"\bNature\b", "Nature"),
        (r"\bPreprints\b", "Preprints"),
        (r"\bmedRxiv\b", "medRxiv"),
    ]
    candidates = []
    if bib_entry and bib_entry.get("venue_raw"):
        candidates.append(bib_entry["venue_raw"])
    if isinstance(meta_venue, dict):
        if meta_venue.get("abbr"):
            candidates.append(str(meta_venue["abbr"]))
        if meta_venue.get("name"):
            candidates.append(str(meta_venue["name"]))

    for cand in candidates:
        c = cand.strip()
        if not c or c.lower() in {"arxiv", "unknown", ""}:
            continue
        if c.lower().startswith("arxiv preprint"):
            continue
        for pat, label in abbr_patterns:
            if re.search(pat, c, re.I):
                return f"{label} {year}"
        if len(c) <= 45:
            return c if str(year) in c else f"{c} {year}"
        # Compact long proceedings title
        c_short = re.sub(r"^Proceedings of (the )?", "", c, flags=re.I)
        c_short = re.sub(r"\b20\d{2}\b", "", c_short).strip(" ,:-")
        if len(c_short) > 42:
            c_short = c_short[:39].rsplit(" ", 1)[0] + "..."
        return f"{c_short} {year}"

    if pub_track == "preprint":
        return f"arXiv {year}"
    return f"Published {year}"


def map_axis1_substrate(pid: str, wm_target: str) -> str:
    if wm_target == "full_observation":
        if pid in PIXEL_VIDEO_IDS:
            return "Pixel / Video Rollouts"
        if pid in SPATIAL_3D_PHYSICS_IDS:
            return "3D / Active-View / Physics"
        return "Natural Language & DOM Observations"
    mapping = {
        "text_structured": "Structured Text & Schemas",
        "state_delta": "State Deltas",
        "graph_symbolic": "Symbolic Graphs",
        "belief": "Explicit Belief Carriers",
        "executable_code": "Executable Code & PDDL",
        "latent": "Latent & Visual Features",
        "none_prompt_only": "Prompt-Only Implicit Probes",
    }
    return mapping[wm_target]


def map_axis2_coupling(
    pid: str,
    substrate: str,
    wm_interface: str,
    audit_item: dict[str, Any],
    title: str,
) -> str:
    if pid in FLAGSHIP_OVERRIDES and "axis2_coupling" in FLAGSHIP_OVERRIDES[pid]:
        return FLAGSHIP_OVERRIDES[pid]["axis2_coupling"]

    points = audit_item.get("points") or []
    fams = {((pt.get("mechanism") or {}).get("family") or "") for pt in points}
    phases = {((pt.get("location") or {}).get("phase") or "") for pt in points}
    title_l = title.lower()

    # 1. Hybrid / Co-Evolution
    if (
        "co-evolv" in title_l
        or "coevolv" in title_l
        or "self-evolv" in title_l
        or (wm_interface == "co_training" and bool(fams & {"generated_environment", "synthesized_data", "visual_imagination", "text_prediction"}))
        or ({"joint_learning", "generated_environment"} <= fams)
    ):
        return "Hybrid / Co-Evolution"

    # 2. Deployment-Free Internalized
    if (
        "internalized_model" in fams
        or wm_interface == "co_training"
        or (wm_interface == "in_llm_internal" and ("training" in phases or "joint_learning" in fams))
        or ("joint_learning" in fams and "inference" not in phases)
    ):
        return "Deployment-Free Internalized"

    # 3. Decoupled External Engine
    if (
        wm_interface in {"explicit_module", "code_executable", "generative_simulator"}
        or substrate in {"Executable Code & PDDL", "Pixel / Video Rollouts", "3D / Active-View / Physics"}
        or (wm_interface == "evaluation_harness" and substrate != "Prompt-Only Implicit Probes")
    ):
        return "Decoupled External Engine"

    # 4. Shared-Backbone Loop (in-context loops, prompted rollouts, shared search)
    return "Shared-Backbone Loop"


def map_axis3_consumption(audit_item: dict[str, Any]) -> list[str]:
    scope_status = audit_item.get("scope_status")
    if scope_status == "evaluation_only":
        return ["Evaluation, Benchmarks & Probes"]

    pathways: list[str] = []
    seen = set()

    def add(p: str) -> None:
        if p not in seen:
            seen.add(p)
            pathways.append(p)

    for pt in audit_item.get("points") or []:
        loc = pt.get("location") or {}
        phase = loc.get("phase") or ""
        step = loc.get("step") or ""
        role = loc.get("role") or ""
        fam = (pt.get("mechanism") or {}).get("family") or ""

        if (
            role in {"belief_state_model", "user_model_tom"}
            or fam in {"belief_update", "user_belief", "state_reconstruct", "forecast_retrieval", "structured_prior"}
            or step in {"context", "intent"}
        ):
            add("Epistemic Grounding & Retrieval")

        if (
            role == "reasoning_core"
            or fam in {"text_prediction", "code_search", "visual_imagination", "latent_prediction", "candidate_value", "response_distribution"}
            or step in {"plan", "act"}
        ):
            add("Deliberative Foresight & Search")

        if (
            role == "safety_verifier"
            or fam in {"predictive_guard", "feedback_repair", "executable_verification"}
            or step in {"commit", "diagnose", "feedback", "reflect"}
        ):
            add("Safety Guardrails & Recovery")

        if (
            phase == "training"
            or role in {"policy_cotraining", "data_engine", "environment", "user_simulator", "implicit_capability"}
            or fam in {"joint_learning", "internalized_model", "generated_environment", "synthesized_data", "verified_data", "training_signal", "persona_simulation", "executable_environment"}
        ):
            add("Training, Surrogate RL & Co-Evolution")

        if (
            phase == "evaluation"
            or role == "eval_target"
            or fam in {"prediction_audit", "decision_utility", "internal_probe", "construction_audit"}
        ):
            add("Evaluation, Benchmarks & Probes")

    if not pathways:
        add("Deliberative Foresight & Search")

    # Canonical ordering
    order = [
        "Epistemic Grounding & Retrieval",
        "Deliberative Foresight & Search",
        "Safety Guardrails & Recovery",
        "Training, Surrogate RL & Co-Evolution",
        "Evaluation, Benchmarks & Probes",
    ]
    return [p for p in order if p in seen]


def map_eval_role(audit_item: dict[str, Any], title: str) -> str:
    points = audit_item.get("points") or []
    fams = {((pt.get("mechanism") or {}).get("family") or "") for pt in points}
    roles = {((pt.get("location") or {}).get("role") or "") for pt in points}
    phases = {((pt.get("location") or {}).get("phase") or "") for pt in points}
    scope_status = audit_item.get("scope_status")
    tl = title.lower()

    if scope_status != "evaluation_only" and "evaluation" not in phases and "eval_target" not in roles:
        return "none"

    if any(k in tl for k in ("security", "false prophets", "attack", "safety", "fail", "veriphy", "optimism", "vulnerability")):
        return "security_failure_audit"
    if "decision_utility" in fams:
        return "closed_loop_utility"
    if ("generated_environment" in fams or "persona_simulation" in fams or "user_simulator" in roles or "environment" in roles) and (
        "evaluation" in phases or "benchmark" in tl or "simulat" in tl or "testbed" in tl or "alignuser" in tl or "gui-cc" in tl
    ):
        return "wm_as_testbed"
    if fams & {"prediction_audit", "internal_probe", "construction_audit"}:
        return "intrinsic_probe"
    return "closed_loop_utility" if scope_status == "evaluation_only" else "none"


def extract_short_name(pid: str, title: str) -> str:
    if pid in FLAGSHIP_OVERRIDES and FLAGSHIP_OVERRIDES[pid].get("short_name"):
        return FLAGSHIP_OVERRIDES[pid]["short_name"]
    if ":" in title:
        prefix = title.split(":", 1)[0].strip()
        if 2 <= len(prefix) <= 28 and len(prefix.split()) <= 3:
            if not re.match(r"^(Can|Do|Does|How|Why|What|When|Is|Are|Towards|Toward|Beyond|From|On|A|An|The)\b", prefix, re.I):
                return prefix
    return ""


def extract_english_summary(pid: str, abstract: str, title: str, max_len: int = 195) -> str:
    if pid in FLAGSHIP_OVERRIDES and FLAGSHIP_OVERRIDES[pid].get("summary"):
        return FLAGSHIP_OVERRIDES[pid]["summary"]

    txt = re.sub(r"\s+", " ", (abstract or "").replace("|", "/").strip())
    txt = re.sub(r"^Abstract[:.\s]*", "", txt, flags=re.I)
    # Clean raw LaTeX commands sometimes present in arXiv abstracts
    txt = re.sub(r"\\(?:textbf|textit|emph|texttt|text|mathrm|mathbf|mathcal)\{([^{}]*)\}", r"\1", txt)
    txt = txt.replace("\\&", "&").replace("\\%", "%").replace("\\_", "_")
    txt = re.sub(r"\\[a-zA-Z]+", "", txt)
    txt = txt.replace("{", "").replace("}", "")
    txt = re.sub(r"\s+", " ", txt).strip()
    sents = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])", txt)

    primary_pat = re.compile(
        r"\b(we (propose|introduce|present|develop|design|construct|build|formulate|study|investigate|evaluate|benchmark|audit|demonstrate|show)|"
        r"this (paper|work|study) (proposes|introduces|presents|investigates|evaluates|examines|develops)|"
        r"our (framework|method|approach|model|system|benchmark|study|analysis) (proposes|introduces|enables|integrates|combines|evaluates|shows))\b",
        re.I,
    )
    secondary_pat = re.compile(
        r"\b(propose|introduce|present|benchmark|evaluate|audit|framework|world model|simulator)\b",
        re.I,
    )

    chosen = ""
    for pat in (primary_pat, secondary_pat):
        for s in sents:
            if pat.search(s) and 35 <= len(s) <= 260:
                chosen = s
                break
        if chosen:
            break
    if not chosen:
        for s in sents:
            if primary_pat.search(s) and len(s) >= 35:
                chosen = s
                break
    if not chosen and sents:
        chosen = sents[0]

    # Strip boilerplate lead-ins for crisp scannable table cells
    lead_patterns = [
        r"^(In this (paper|work|study|article),\s*)",
        r"^(To (address|bridge|overcome|solve|mitigate|tackle) (this|these|such)[^,]{0,45},\s*)",
        r"^(Motivated by [^,]{0,45},\s*)",
        r"^(Here,\s*)",
    ]
    for lp in lead_patterns:
        updated = re.sub(lp, "", chosen, flags=re.I).strip()
        if len(updated) >= 30:
            chosen = updated[0].upper() + updated[1:]

    chosen = chosen.replace("|", "/").replace("\r", " ").replace("\n", " ")
    chosen = re.sub(r"\s+", " ", chosen).strip()

    if len(chosen) > max_len:
        cut = chosen[: max_len - 3]
        for sep in ("; ", ", which ", ", where ", " -- ", ". "):
            idx = cut.rfind(sep)
            if idx > 95:
                cut = cut[:idx]
                break
        else:
            cut = cut.rsplit(" ", 1)[0]
        chosen = cut.rstrip(" ,;:-") + "..."

    if len(chosen) < 15:
        chosen = f"Empirical study on {title.replace('|', '/')[:160]}."
    return chosen


def format_authors(raw_authors: list[Any]) -> list[str]:
    names: list[str] = []
    for a in raw_authors or []:
        if isinstance(a, dict):
            n = (a.get("name") or "").strip()
        else:
            n = str(a).strip()
        if n:
            names.append(n)
    return names or ["Unknown Author"]


def build_url(pid: str, arxiv_id: str, doi: str) -> str:
    if arxiv_id:
        return f"https://arxiv.org/abs/{arxiv_id}"
    if doi:
        return f"https://doi.org/{doi}"
    if pid.startswith("arxiv:"):
        return f"https://arxiv.org/abs/{pid.split(':', 1)[1]}"
    if pid.startswith("doi:"):
        return f"https://doi.org/{pid.split(':', 1)[1]}"
    raise ValueError(f"Cannot resolve canonical URL for {pid}")


def ingest(
    snapshot_path: Path,
    library_path: Path,
    audit_path: Path,
    bib_path: Path,
    metadata_path: Path,
    out_path: Path,
) -> dict[str, Any]:
    snap = json.loads(snapshot_path.read_text(encoding="utf-8"))
    lib = json.loads(library_path.read_text(encoding="utf-8"))
    audit = json.loads(audit_path.read_text(encoding="utf-8"))
    bib_entries = parse_bibtex(bib_path)

    meta_by_id: dict[str, dict[str, Any]] = {}
    if metadata_path.exists():
        raw_meta = json.loads(metadata_path.read_text(encoding="utf-8"))
        for item in raw_meta.get("papers", []):
            meta_by_id[item["id"]] = item

    audit_by_id = {item["paper_id"]: item for item in audit["items"]}

    # Index BibTeX by arXiv ID, DOI, and normalized title
    bib_by_arxiv = {b["arxiv_id"]: b for b in bib_entries if b["arxiv_id"]}
    bib_by_doi = {b["doi"]: b for b in bib_entries if b["doi"]}
    bib_by_title = {norm_title(b["title"]): b for b in bib_entries if b["title"]}
    # Manual alias for BibTeX titles with added acronym prefix (e.g., ViMo)
    bib_alias_by_pid = {"arxiv:2504.13936": "vimo2025"}
    bib_by_key = {b["key"]: b for b in bib_entries}

    papers: list[dict[str, Any]] = []
    for pid in sorted(snap.keys()):
        rec = snap[pid]["record"]
        lib_rec = lib[pid]
        audit_item = audit_by_id[pid]
        meta_rec = meta_by_id.get(pid, {})

        # Prefer clean punctuated title from reading snapshot over punctuation-stripped metadata
        raw_t_snap = re.sub(r"\s+", " ", (rec.get("title") or "").strip())
        raw_t_meta = re.sub(r"\s+", " ", (meta_rec.get("title") or "").strip())
        raw_t_audit = re.sub(r"\s+", " ", (audit_item.get("title") or "").strip())
        title = raw_t_snap or raw_t_audit or raw_t_meta
        # If snapshot title is ALL-CAPS (e.g. from PDF header), prefer mixed-case meta/audit title
        if title.isupper() and len(title) > 12:
            if raw_t_meta and not raw_t_meta.isupper():
                title = raw_t_meta
            elif raw_t_audit and not raw_t_audit.isupper():
                title = raw_t_audit
            else:
                title = title.title()

        raw_arxiv = (meta_rec.get("arxiv_id") or rec.get("arxiv_id") or "").strip()
        arxiv_id = raw_arxiv if re.match(r"^\d{4}\.\d{4,5}(v\d+)?$", raw_arxiv) else ""
        if not arxiv_id and pid.startswith("arxiv:"):
            cand = pid.split(":", 1)[1]
            if re.match(r"^\d{4}\.\d{4,5}(v\d+)?$", cand):
                arxiv_id = cand
        doi = (meta_rec.get("doi") or "").strip()
        if not doi and pid.startswith("doi:"):
            doi = pid.split(":", 1)[1]
        if not arxiv_id and doi:
            m_arx_doi = re.search(r"10\.48550/arxiv\.(\d{4}\.\d{4,5})", doi, re.I)
            if m_arx_doi:
                arxiv_id = m_arx_doi.group(1)

        year = int(rec.get("year") or meta_rec.get("year") or 2026)

        bib_match = None
        if pid in bib_alias_by_pid and bib_alias_by_pid[pid] in bib_by_key:
            bib_match = bib_by_key[bib_alias_by_pid[pid]]
        elif arxiv_id and arxiv_id in bib_by_arxiv:
            bib_match = bib_by_arxiv[arxiv_id]
        elif doi and doi.lower() in bib_by_doi:
            bib_match = bib_by_doi[doi.lower()]
        elif norm_title(title) in bib_by_title:
            bib_match = bib_by_title[norm_title(title)]

        raw_track = lib_rec.get("pub_track") or meta_rec.get("pub_track") or "preprint"
        pub_track = "preprint" if raw_track == "preprint" else "peer_reviewed"
        venue = normalize_venue(meta_rec.get("venue"), bib_match, year, pub_track)
        url = build_url(pid, arxiv_id, doi)

        scope_group = (
            "evaluation_study"
            if audit_item.get("scope_status") == "evaluation_only"
            else "method_system"
        )
        axis1 = map_axis1_substrate(pid, rec.get("wm_target", "text_structured"))
        axis2 = map_axis2_coupling(pid, axis1, lib_rec.get("wm_interface", ""), audit_item, title)
        axis3 = map_axis3_consumption(audit_item)

        task_domain = lib_rec.get("task_domain") or "other"
        domain_group, domain = TASK_DOMAIN_MAP.get(
            task_domain,
            ("General Benchmarks & Cross-Domain", "General Benchmarks & Cross-Domain"),
        )
        eval_role = map_eval_role(audit_item, title)

        non_text_verified = (
            scope_group == "method_system"
            and pid not in NONTEXT_BENCHMARK_EXCLUDE_IDS
            and (
                pid in PIXEL_VIDEO_IDS
                or pid in SPATIAL_3D_PHYSICS_IDS
                or pid in LATENT_VISUAL_NONTEXT_IDS
            )
        )

        entry: dict[str, Any] = {
            "id": pid,
            "title": title,
            "short_name": extract_short_name(pid, title),
            "authors": format_authors(meta_rec.get("authors", [])),
            "year": year,
            "venue": venue,
            "pub_track": pub_track,
            "url": url,
            "arxiv_id": arxiv_id,
            "doi": doi,
            "scope_group": scope_group,
            "cited_in_survey": bib_match is not None,
            "bib_key": bib_match["key"] if bib_match else None,
            "flagship": bool(FLAGSHIP_OVERRIDES.get(pid, {}).get("flagship", False)),
            "non_text_verified": non_text_verified,
            "axis1_substrate": axis1,
            "axis2_coupling": axis2,
            "axis3_consumption": axis3,
            "domain_group": domain_group,
            "domain": domain,
            "eval_role": eval_role,
            "summary": extract_english_summary(pid, meta_rec.get("abstract", ""), title),
            "added_date": CORPUS_CUTOFF,
        }
        papers.append(entry)

    # Sort deterministically: flagship first, then newest year desc, peer-reviewed first, id asc
    papers.sort(
        key=lambda p: (
            -p["year"],
            0 if p["flagship"] else 1,
            0 if p["cited_in_survey"] else 1,
            0 if p["pub_track"] == "peer_reviewed" else 1,
            p["id"],
        )
    )

    payload = {
        "metadata": {
            "survey_title": "World Models in LLM-Based Agents: Substrates, Coupling, Consumption, and Evidence",
            "authors": ["Yishuo Li", "Qi Zhang", "Cong Wang", "Liang Hu", "Yunfan Ren", "Lei Zhu", "Heng Tao Shen"],
            "affiliation": "Tongji University",
            "corpus_cutoff": CORPUS_CUTOFF,
            "schema_version": "1.0.0",
            "total_papers": len(papers),
            "method_systems": sum(1 for p in papers if p["scope_group"] == "method_system"),
            "evaluation_studies": sum(1 for p in papers if p["scope_group"] == "evaluation_study"),
            "peer_reviewed": sum(1 for p in papers if p["pub_track"] == "peer_reviewed"),
            "preprints": sum(1 for p in papers if p["pub_track"] == "preprint"),
            "verified_non_text_studies": sum(1 for p in papers if p["non_text_verified"]),
            "non_text_substrate_total": sum(
                1
                for p in papers
                if p["axis1_substrate"]
                in {"Pixel / Video Rollouts", "3D / Active-View / Physics", "Latent & Visual Features"}
            ),
            "cited_in_survey_core": sum(1 for p in papers if p["cited_in_survey"]),
            "total_bib_references": len(bib_entries),
            "flagship_count": sum(1 for p in papers if p["flagship"]),
        },
        "papers": papers,
    }

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(description="Ingest verified living corpus into data/papers.json.")
    parser.add_argument("--snapshot", type=Path, default=DEFAULT_SNAPSHOT)
    parser.add_argument("--library", type=Path, default=DEFAULT_LIBRARY)
    parser.add_argument("--audit", type=Path, default=DEFAULT_AUDIT)
    parser.add_argument("--bib", type=Path, default=DEFAULT_BIB)
    parser.add_argument("--metadata", type=Path, default=DEFAULT_METADATA)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()

    payload = ingest(args.snapshot, args.library, args.audit, args.bib, args.metadata, args.out)
    m = payload["metadata"]
    papers = payload["papers"]
    print(f"Wrote {args.out} ({m['total_papers']} papers)")
    print(
        f"  Scope: {m['method_systems']} method systems + {m['evaluation_studies']} evaluation studies"
    )
    print(
        f"  Track: {m['peer_reviewed']} peer-reviewed + {m['preprints']} preprints"
    )
    print(
        f"  Verified non-text method studies: {m['verified_non_text_studies']} | "
        f"Cited in survey core: {m['cited_in_survey_core']} (of {m['total_bib_references']} bib refs) | "
        f"Flagships: {m['flagship_count']}"
    )
    print("  Axis I Substrates:")
    for k, v in Counter(p["axis1_substrate"] for p in papers).most_common():
        print(f"    - {k}: {v}")
    print("  Axis II Coupling:")
    for k, v in Counter(p["axis2_coupling"] for p in papers).most_common():
        print(f"    - {k}: {v}")
    print("  Axis III Consumption (multi-label):")
    c3 = Counter(x for p in papers for x in p["axis3_consumption"])
    for k, v in c3.most_common():
        print(f"    - {k}: {v}")
    print("  Domains:")
    for k, v in Counter(p["domain"] for p in papers).most_common():
        print(f"    - {k}: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
