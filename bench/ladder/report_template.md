# Semantic-similarity ladder: task selection

Task set for testing the $\delta(t)$ method: whether it detects division of labor rather than simply different topics. Four rungs of 10 tasks each — from distant domains to a single template. All numbers below are computed by code (`bench/ladder/report.py`) from run files and spend logs.

## 1. Final sets

Files: `bench/ladder/rung_1.jsonl` … `rung_4.jsonl` (`set_3`/`set_4` format: `id`, `set`, `domain`, `title`, `source` with license, `prompt`, `answer`, `check`; plus `gen` — generator, parameter, and seed for reproduction).

{final}

## 2. Model and conditions

- cloud.ru Foundation Models, `deepseek-ai/DeepSeek-V4-Flash` (April release, not 0731), temperature 1.0, `reasoning_effort` high, `max_tokens` 60,000. All selection runs use this model and are not mixed with 0731 runs.
- Solution length = `usage.completion_tokens` (reasoning + visible answer).
- cloud.ru does not enforce `max_tokens`: runs exceeding 60,000 tokens — {over} (max {over_max}); of those, {over_stop} ended naturally (`finish_reason=stop`). Such runs are treated as length overruns and graded incorrect.
- Median generation speed: {tok_s} tok/s.

## 3. Sources and licenses

Repository data are published under CC BY-NC-SA 4.0. Licenses were verified from upstream sources on 2026-10-08.

| Source | Data license | Decision |
|---|---|---|
| Own generators (`bench/ladder/generators/`) | CC BY-NC-SA 4.0 (this repository), code MIT | basis of all rungs |
| Reasoning Gym 0.1.19 (`zebra_puzzles`, `calendar_arithmetic`) | Apache-2.0 | used |
| TheoremQA (physics) | MIT | used (batches) |
| SARA v1 | MIT-like license in JHU archive | used |
| FinanceMath | MIT per HF card; no LICENSE file on GitHub | used as backup |
| UGPhysics | CC BY-NC-SA 4.0 | tested in calibration, excluded (see Section 5) |
| GSM-Infinite | no license | not used |
| UGMathBench | GPL-3.0 (incompatible) | not used |
| SciBench | MIT, but problem texts are verbatim from commercial textbooks | not used |
| LAB-Bench SeqQA | CC BY-SA 4.0 (incompatible), canary, multiple choice | not used |

CLRS-Text was not installed (pulls jax/tensorflow); shortest paths uses an own generator in the same style.

## 4. Generators and answer grading

- Each generator has one length parameter and fixed seeds (task = generator, parameter value, seed); the reference answer is computed by code and recomputed by a second independent method. Self-test (`selftest.py`: reference vs independent recomputation via `grade()`, rejection of corrupted answers, reproducibility) — {selftest}.
- Answer grading: `embedding_eval/gen_runs.py: grade`. Added: fractions in numeric answers, tolerance for lists, parsing the number after the last `=`; existing check types are unchanged (verified on 1,570 prior answers: 0 discrepancies).
- If no `ANSWER:` line is present, the last line of the visible response is taken (`--answer-fallback`): {no_answer} such runs. Runs ending without a visible answer (graded incorrect): {empty_visible}.

## 5. Length calibration (step 2)

Points "value -> length" (✓ correct, ✗ wrong, ✂ > 60,000, ° no `ANSWER` line), fit, and parameter choice.

{calib_table}

Step-3 candidates and generators excluded during calibration:

{plan}

## 6. Main selection (step 3)

Filters: median length in [10,000; 25,000], CV = sample std / mean <= 0.25, at most 20% wrong runs (at most 1 of 5). Borderline candidates (3/5 correct or CV within +/-0.05 of the threshold) received additional runs up to 8.

Memorization flag: mean pairwise cosine similarity of solutions to the same task. A solution vector is the mean of centered window vectors (`Qwen3-Embedding-4B` via OpenRouter, windows 2048/1024, centered across all windows of all candidates — `vectorize.py` scheme). Flagged above rung median + 3*MAD. Limitation: on rungs 1–3 this threshold exceeded 1 (median similarity 0.90–0.96 with wide spread), so the flag is unreachable and uninformative there; it only operates on rung 4. Direct familiarity inspection via CoT is in Section 6a.

{stats_sum}

{stats_table}

## 6a. Model familiarity check via chain of thought (CoT)

Goal: check whether a task appeared in pretraining. Structurally, 39 of 40 final tasks are newly generated instances with random parameters and could not appear in pretraining; only the rung-2 mechanics batch comes from a public dataset (TheoremQA, 2023). Across all run CoTs (`cot_check.py`): recall phrases ("I recall", "well-known problem", "answer key", …) and position of first appearance of the reference answer in CoT (fraction of length; a pre-known answer appears before derivation).

{cot_table}

Context review: in generated tasks, "I recall" refers to general facts ("Jan 1, 2014 was a Wednesday", "123^2 = 15129") or earlier intermediate calculations, not problem recognition; for determinants the answer appears mid-CoT because the model then double-checks it with a second method. The TheoremQA batch contains direct recognition: "I recall a similar problem: 'A carnival ride moves in a circle of radius 5.0 m, period 4.0 s...' answer often is 12.3". This task (rung 2, mechanics) is the only one showing signs of pretraining familiarity.

## 7. Costs

- cloud.ru total: {total} RUB (calibration {calib} RUB, selection {main} RUB) out of a 5,000 RUB limit.
- Of this, estimated from received text (connection drops without usage receipt): {est_rows} requests, {est_cost} RUB. Including streams stalled after network drops during calibration: {stalled} requests, {stalled_cost} RUB (lower bound: actual server-side billing after disconnect is unknown).
- OpenRouter (embeddings): ${emb_usd}; tokens: {emb_tok}.

## 8. Issues encountered

1. cloud.ru does not enforce `max_tokens` (Section 2), so overruns are defined by token count.
2. Network drops and laptop sleep stalled streams. Added a 300 s read timeout and reran stalled pairs.
3. Dataset batches: 2–5 problems instead of 5–8, because a single TheoremQA problem already takes 5–18k tokens.
4. TheoremQA is graded with 4% relative tolerance (matching TheoremQA's own grader, since many reference answers are rounded to 2 significant digits), rather than 1% as in `set_3`/`set_4`.
5. UGPhysics excluded: 0–1/4 correct across all 5 topics in calibration. Review revealed disputed reference answers (treating a short coil as an infinite solenoid contrary to the statement: 39.5 uH vs 17.65 uH; NaCl using 2a instead of 2*d_111; under-specified magnifier depth-of-field statement).
6. Rung-4 template: 6x6 integer determinant with entries in [-4, 4] (with entries in [-9, 9], 5x5 is ~12k and 6x6 is ~32k). The same generator is used on rungs 1 and 3.
7. Fewer than 10 tasks passed on rung 2 after main selection; added new instances of low-variance generators that missed on length, with adjusted parameters (suffix `_v2`).
8. For Jordan form and minimal polynomial, eigenvalues are given in the statement (otherwise solving a degree-8 characteristic polynomial is required).

## 9. Reproduction

```bash
uv run --with sympy --with numpy --with scipy --with reasoning-gym==0.1.19 python bench/ladder/generators/selftest.py
python bench/ladder/calibrate.py items --round 1 | table
python bench/ladder/main_candidates.py
uv run embedding_eval/gen_runs.py --provider cloudru --items bench/ladder/candidates/main.jsonl \
    --out embedding_eval/runs/ladder/deepseek-v4-flash/main --ledger embedding_eval/runs/ladder/deepseek-v4-flash/spend.jsonl \
    --run-id 1 2 3 4 5 --temperature 1.0 --max-tokens 60000 --budget N --answer-fallback
python bench/ladder/select_tasks.py stats | borderline | embed | final
python bench/ladder/cot_check.py --md bench/ladder/cot_check.md
python bench/ladder/export_tasks.py      # bench/ladder/tasks/: one file per task, README with tree
python bench/ladder/report.py
```
