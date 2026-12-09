# Documentation Index

## Core Reference
- [PAPER_TASKS.md](PAPER_TASKS.md) — Complete catalog of benchmark problem sets used in the paper and experiments (`set_v3`, `set_v2`, `ladder v1`, `set_3`, `set_4`), with summary tables and full task statements.
- [PIPELINE.md](PIPELINE.md) — Stateful agent runner contract, conditions, audit/recovery guarantees, cost controls, and protocol v2 specification.
- [SWARM_PROMPTS.md](SWARM_PROMPTS.md) — Exact system and turn prompts exported from the current pipeline code (`scripts/export_prompts.py`).
- [DEVELOPMENT.md](DEVELOPMENT.md) — Local environment setup, credentials, and running tests.

## Experiment Notes (`notes/`)
Chronological logs and design notes from intermediate studies:
- [notes/RESEARCH_CONTEXT.md](notes/RESEARCH_CONTEXT.md) — Initial handoff context and research plan notes.
- [notes/PILOT_FINDINGS.md](notes/PILOT_FINDINGS.md) — Stateful pilot geometry vs. legacy plots (v1 and v2).
- [notes/LEGACY_EFFECT_DIAGNOSIS.md](notes/LEGACY_EFFECT_DIAGNOSIS.md) — Controlled offline diagnosis of task-allocation confounding in legacy plots.
- [notes/DIAGNOSTICS_AND_NEXT_EXPERIMENTS.md](notes/DIAGNOSTICS_AND_NEXT_EXPERIMENTS.md) — Unequal lengths, vector dropout ($N$ effects), and three-group replicate series.
- [notes/WINDOW_AND_OVERLAP_STUDY.md](notes/WINDOW_AND_OVERLAP_STUDY.md) — Uniform full-window rules, trimming, supplementation, and gradual reporting pilot.
- [notes/STEP_PROMPT_PILOT.md](notes/STEP_PROMPT_PILOT.md) — Explicit two-step distribution prompts (`send` then `claim`) and repeat evaluation.
- [notes/ASYNC_DIALOGUE_AND_TIME_PLAN.md](notes/ASYNC_DIALOGUE_AND_TIME_PLAN.md) — Design proposal for asynchronous dialogue entry and shared elapsed observation time.

## Reference Figures (`reference/`)
Preserved baseline figures from the initial hackathon experiments (`set4-mixed-population.png`, `set4-window400-stride200.png`, `set4-window4096-stride2048.png`).
