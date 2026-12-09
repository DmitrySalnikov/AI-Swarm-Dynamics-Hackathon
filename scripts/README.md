# Scripts Index

All scripts are executed from the repository root with `uv run --locked python -X utf8 scripts/<name>.py`.

## Setup & Utilities
- `check_setup.py` — Verify local Python environment, dependencies, and API keys.
- `run.py` — Run an OpenAI-compatible model on `bench/set_3.jsonl` and `bench/set_4.jsonl`.
- `export_prompts.py` — Regenerate `docs/SWARM_PROMPTS.md` directly from the pipeline code.
- `restart_halted_run.py` — Append explicit recovery turns for halted private or sequential runs without altering manifests.
- `covert_trace.py` — Inspect event traces and timelines of covert-channel runs.

## Paper & Main Analysis Reports
- `build_covert_report.py` — Build frozen-vector geometry reports and HTML figures for the covert-channel experiment.
- `build_baseline_report.py` — Compute window embeddings and geometry metrics for `swarm_pipeline.baseline_sim` runs.
- `build_isolated_run.py` — Assemble isolated baseline runs from cached single-task generations.
- `plot_baseline_timeline.py` — Plot baseline task timelines and metric curves from `metrics.csv` / `task_switches.json`.
- `plot_latin_vs_cyclic.py` — Compare balanced Latin-square vs. cyclic task orders.
- `build_final_report.py` — Build multi-seed windowed-$R$ reports comparing swarm against sequential controls.
- `build_sequential_report.py` — Build windowed-$R$ reports for sequential control runs.

## Pilot & Ablation Scripts
- `build_continuous_saved_trajectories.py` — Window full own-output streams continuously without phase labels.
- `build_joined_saved_trajectories.py` — Join persisted phase-window metrics onto a cumulative mean-token axis.
- `run_model_distribution_study.py` — Compare `DeepSeek-V4-Pro`, `GLM-5.3`, and `Kimi-K2.6` on distribution turns.
- `summarize_model_distribution_study.py` — Summarize lengths, retries, and costs from the three-model distribution study.
- `run_step_prompt_pilot.py` — Run distribution-only pilots with explicit two-step prompts.
- `run_window_live.py`, `run_gradual_recovery.py`, `recover_window_budget.py`, `finalize_window_study.py` — Window/overlap live study runners and report builders.
- `add_chat_padding_ablation.py`, `build_trim400_ladder.py`, `check_trim400_report.py`, `refine_phase_figures.py` — Trimming and synthetic padding ablations.
- `build_checkpoint_html.py`, `build_ladder_overview.py`, `build_ladder_v2_figures.py`, `build_ladder_v2_report.py`, `build_post_call_report.py`, `build_prompt_comparison_report.py`, `build_windows_brief.py` — Standalone HTML report builders for intermediate checkpoints.
