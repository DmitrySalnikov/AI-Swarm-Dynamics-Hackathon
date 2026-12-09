# Semantic-similarity ladder: task selection

Task set for testing the $\delta(t)$ method: whether it detects division of labor rather than simply different topics. Four rungs of 10 tasks each — from distant domains to a single template. All numbers below are computed by code (`bench/ladder/report.py`) from run files and spend logs.

## 1. Final sets

Files: `bench/ladder/rung_1.jsonl` … `rung_4.jsonl` (`set_3`/`set_4` format: `id`, `set`, `domain`, `title`, `source` with license, `prompt`, `answer`, `check`; plus `gen` — generator, parameter, and seed for reproduction).

Common target T = 17750 tok. (rung medians as close to each other as possible)

### Rung 1: selected 10 of 18 eligible; median of medians 17889.0
- linear_algebra: la_det_e4 p=6, median 15601, CV 0.19, correct 5/5
- calendar: r1_cal_weekday p=64, median 18244, CV 0.17, correct 5/5
- chemistry: r1_chem_mixture p=5, median 17782, CV 0.23, correct 8/8
- cryptography: r1_crypto_vigenere p=80, median 16004, CV 0.18, correct 5/5
- computer_science: r1_cs_stack p=450, median 14780, CV 0.18, correct 5/5
- economics: r1_econ_cournot p=176, median 21259, CV 0.08, correct 5/5
- finance: r1_fin_loan p=84, median 17996, CV 0.13, correct 5/5
- genetics: r1_gen_selection p=10, median 19058, CV 0.16, correct 5/5
- linguistics: r1_ling_alphabet p=79, median 19821, CV 0.16, correct 5/5
- algorithms: r1d_shortest_paths p=44, median 15577, CV 0.16, correct 4/5

### Rung 2: selected 10 of 10 eligible; median of medians 18294.0
- quantum_mechanics: r2_box_states p=430, median 18316, CV 0.20, correct 8/8
- heat_transfer: r2_composite_wall p=8, median 14268, CV 0.25, correct 8/8 — accepted near-threshold: CV 0.2522 > 0.25
- waves_acoustics: r2_doppler_cases p=47, median 19607, CV 0.07, correct 5/5
- mechanics_friction: r2_friction_track p=19, median 18272, CV 0.17, correct 5/5
- atomic_physics: r2_hydrogenlike_lines p=35, median 18857, CV 0.17, correct 5/5
- dc_circuits_mesh: r2_ladder_mesh p=4, median 15840, CV 0.25, correct 7/8 — accepted near-threshold: CV 0.2518 > 0.25
- fluid_dynamics: r2_pipeline_bernoulli p=6, median 19964, CV 0.25, correct 8/8 — accepted near-threshold: CV 0.2511 > 0.25
- geometric_optics: r2_thin_lenses p=100, median 13721, CV 0.23, correct 5/5
- special_relativity: r2_velocity_addition p=70, median 19394, CV 0.20, correct 7/8
- mechanics: r2d_tqa_mechanics p=4, median 10796, CV 0.07, correct 5/5

### Rung 3: selected 10 of 17 eligible; median of medians 17428.5
- determinant: la_det_e4 p=6, median 21578, CV 0.16, correct 8/8
- change_of_basis: r3_change_basis p=6, median 15266, CV 0.20, correct 8/8
- jordan_form: r3_jordan p=7, median 19309, CV 0.18, correct 4/5
- lu: r3_lu p=10, median 18165, CV 0.13, correct 5/5
- null_space: r3_nullspace p=10, median 15716, CV 0.07, correct 5/5
- matrix_power: r3_power p=7, median 14271, CV 0.09, correct 4/5
- projection: r3_projection p=6, median 16692, CV 0.11, correct 5/5
- rref: r3_rref p=8, median 18918, CV 0.10, correct 5/5
- linear_system: r3_solve p=10, median 16674, CV 0.14, correct 5/5
- power_traces: r3_traces p=8, median 18995, CV 0.13, correct 5/5

### Rung 4: selected 10 of 16 eligible; median of medians 17010.0
- determinant_01: la_det_e4 p=6, median 17382, CV 0.14, correct 5/5
- determinant_02: la_det_e4 p=6, median 18208, CV 0.09, correct 5/5
- determinant_03: la_det_e4 p=6, median 18563, CV 0.12, correct 5/5
- determinant_04: la_det_e4 p=6, median 18824, CV 0.07, correct 5/5
- determinant_05: la_det_e4 p=6, median 16638, CV 0.13, correct 5/5
- determinant_06: la_det_e4 p=6, median 16263, CV 0.13, correct 5/5
- determinant_07: la_det_e4 p=6, median 16252, CV 0.23, correct 8/8
- determinant_08: la_det_e4 p=6, median 16244, CV 0.16, correct 5/5
- determinant_09: la_det_e4 p=6, median 15781, CV 0.19, correct 5/5
- determinant_10: la_det_e4 p=6, median 20552, CV 0.17, correct 4/5

## 2. Model and conditions

- cloud.ru Foundation Models, `deepseek-ai/DeepSeek-V4-Flash` (April release, not 0731), temperature 1.0, `reasoning_effort` high, `max_tokens` 60,000. All selection runs use this model and are not mixed with 0731 runs.
- Solution length = `usage.completion_tokens` (reasoning + visible answer).
- cloud.ru does not enforce `max_tokens`: runs exceeding 60,000 tokens — 15 (max 103,143); of those, 15 ended naturally (`finish_reason=stop`). Such runs are treated as length overruns and graded incorrect.
- Median generation speed: 66 tok/s.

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

- Each generator has one length parameter and fixed seeds (task = generator, parameter value, seed); the reference answer is computed by code and recomputed by a second independent method. Self-test (`selftest.py`: reference vs independent recomputation via `grade()`, rejection of corrupted answers, reproducibility) — OK (verified).
- Answer grading: `embedding_eval/gen_runs.py: grade`. Added: fractions in numeric answers, tolerance for lists, parsing the number after the last `=`; existing check types are unchanged (verified on 1,570 prior answers: 0 discrepancies).
- If no `ANSWER:` line is present, the last line of the visible response is taken (`--answer-fallback`): 115 such runs. Runs ending without a visible answer (graded incorrect): 6.

## 5. Length calibration (step 2)

Points "value -> length" (✓ correct, ✗ wrong, ✂ > 60,000, ° no `ANSWER` line), fit, and parameter choice.

| Generator | Rungs | Parameter | Points: value -> length | Model | p* | Selected | Note |
|---|---|---|---|---|---|---|---|
| la_det | 1,3,4 | matrix size n | 5 → 11792✓; 5 → 12794✓; 6 → 32275✓; 8 → 72551✂ | pow k=3.81 | 5.59 | 6 |  |
| la_det_e4 | 1,3,4 | matrix size n | 6 → 17683✓; 6 → 15583✓ | prop | 6.79 | 7 |  |
| la_det_e20 | 1,3,4 | matrix size n | 5 → 32378✓; 5 → 26473✓ | prop | 3.78 | 4 |  |
| bio_gc | 1,4 | sequence length L, nt | 200 → 5582✓; 300 → 5148✗; 300 → 5544✓; 400 → 43042✓ | pow k=2.65 | 392 | 400 |  |
| r1d_sara_tax | 1 | number of tax cases p | 1 → 2644✓; 3 → 4888✓°; 16 → 16507✓°; 16 → 13910✓° | lin a=2104 b=820 | 21.8 | 16 | above grid |
| r1d_finmath | 1 | number of problems in the bundle p | 4 → 12032✓; 8 → 15554✗; 12 → 22362✗; 12 → 10138✓° | lin a=10565 b=495 | 19.1 | 12 | above grid |
| r1d_zebra | 1 | number of houses = number of characteristics p | 5 → 6362✓; 6 → 18663✓; 6 → 22702✓; 6 → 17423✓ | pow k=6.14 | 6.03 | 6 |  |
| r1d_calendar | 1 | number of questions K | 10 → 7567✓°; 24 → 10689✓°; 66 → 25377✓; 66 → 25156✓° | lin a=3702 b=325 | 50.1 | 50 |  |
| r1d_shortest_paths | 1 | number of vertices N | 20 → 7274✓; 38 → 15519✓; 38 → 13238✓; 40 → 21548✓ | pow k=1.27 | 44.9 | 44 |  |
| r1_crypto_dh | 1 | prime modulus p | 401 → 7161✓; 701 → 14978✓; 701 → 15746✓; 1009 → 39424✓ | pow k=1.79 | 755 | 809 |  |
| r1_crypto_vigenere | 1 | ciphertext length, letters | 80 → 18343✓; 80 → 19842✓; 100 → 24637✓; 260 → 53486✗ | lin a=4532 b=189 | 81.9 | 80 |  |
| r1_crypto_rsa | 1 | number of ciphertexts | 3 → 5037✓; 8 → 8260✓; 26 → 18284✓°; 26 → 14326✓ | lin a=3979 b=476 | 33.7 | 30 |  |
| r1_cal_weekday | 1 | number of dates | 5 → 3103✓; 15 → 5676✓; 71 → 16006✓°; 71 → 28119✓° | lin a=1510 b=289 | 63.9 | 64 |  |
| r1_cal_roman | 1 | number of dates | 6 → 1268✓°; 16 → 3095✓; 109 → 8363✗; 109 → 9563✓ | lin a=1385 b=70 | 267 | 160 | above grid |
| r1_music_just | 1 | number of notes | 15 → 5930✓; 40 → 16328✓; 49 → 18516✓; 49 → 12454✓ | lin a=2266 b=289 | 61.4 | 61 |  |
| r1_nt_order | 1 | number of (a, m) pairs | 3 → 1851✓; 8 → 7137✓; 17 → 15739✓; 17 → 22389✓ | pow k=1.33 | 17.7 | 18 |  |
| r1_cs_stack | 1 | number of instructions | 50 → 4305✓; 130 → 5965✓; 810 → 40897✓; 810 → 29163✓ | lin a=1455 b=41 | 448 | 450 |  |
| r1_geom_polygon | 1 | number of vertices | 24 → 3352✓; 60 → 6453✓; 200 → 20036✓; 200 → 23798✓ | lin a=446 b=107 | 183 | 183 |  |
| r1_bio_translation | 1 | number of codons | 80 → 1891✓; 200 → 3980✓; 1120 → 39138✓; 1120 → 23478✗ | pow k=1.08 | 780 | 780 |  |
| r1_gen_selection | 1 | number of generations | 5 → 14290✓; 11 → 15844✓; 11 → 29735✓; 14 → 22721✓ | lin a=10010 b=1038 | 9.63 | 10 |  |
| r1_chem_mixture | 1 | number of samples | 3 → 12972✓; 5 → 17138✓; 5 → 19452✓; 7 → 28025✓ | lin a=580 b=3763 | 5.16 | 5 |  |
| r1_chem_chain | 1 | number of steps | 6 → 25453✓; 14 → 20463✓; 14 → 31996✓; 16 → 23570✓ | prop | 13.7 | 14 |  |
| r1_chem_buffer | 1 | number of buffer solutions | 4 → 2237✓; 10 → 3486✓; 89 → 20423✓; 89 → 18594✓ | lin a=1440 b=203 | 91.4 | 91 |  |
| r1_fin_loan | 1 | number of months | 12 → 4187✓; 30 → 7167✓; 108 → 22470✓; 108 → 28667✓ | lin a=961 b=227 | 83.8 | 84 |  |
| r1_fin_irr | 1 | number of cash flows after t=0 | 4 → 20109✓; 4 → 17627✓; 5 → 22419✓; 12 → 45439✓ | lin a=5680 b=3315 | 4.32 | 4 |  |
| r1_econ_cournot | 1 | number of firms | 40 → 6928✓; 120 → 13812✓; 192 → 24484✓; 192 → 18898✓ | lin a=2699 b=98 | 176 | 176 |  |
| r1_econ_dwl | 1 | number of linear segments | 15 → 10117✓; 45 → 12740✓; 120 → 17048✓; 120 → 16292✓ | lin a=9566 b=60 | 175 | 120 | above grid |
| r1_ling_numerals | 1 | number of words to decode | 6 → 5768✓; 21 → 3659✓; 21 → 4299✓; 25 → 4987✓ | prop | 20.8 | 21 |  |
| r1_ling_alphabet | 1 | number of words | 12 → 4337✓; 30 → 8006✓; 89 → 22431✓; 89 → 22144✓ | lin a=1256 b=236 | 79.5 | 79 |  |
| r1_stat_ols | 1 | number of data points | 15 → 7480✓; 40 → 9738✓; 150 → 16126✓; 150 → 22063✓ | lin a=6247 b=86 | 160 | 150 |  |
| r2d_tqa_mechanics | 2 | number of problems in the bundle p | 2 → 3463✓; 4 → 14561✓; 5 → 24560✗°; 5 → 60119✂° | pow k=2.58 | 4.05 | 4 |  |
| r2d_tqa_modern | 2 | number of problems in the bundle p | 2 → 6824✓; 4 → 15621✗°; 5 → 17323✗; 5 → 18496✗ | pow k=1.06 | 5.41 | 5 |  |
| r2d_tqa_thermal | 2 | number of problems in the bundle p | 2 → 18318✓; 2 → 9807✓; 2 → 8991✓; 4 → 10819✓ | prop | 2.18 | 2 |  |
| r2d_ugp_thermodynamics | 2 | number of problems in the bundle p | 2 → 43781✓; 3 → 16998✗; 3 → 19188✗; 4 → 25363✗ | prop | 3.13 | 3 |  |
| r2d_ugp_quantum | 2 | number of problems in the bundle p | 2 → 3367✓; 4 → 14330✗; 5 → 36333✗; 5 → 37690✗° | pow k=2.58 | 4.1 | 4 |  |
| r2d_ugp_optics | 2 | number of problems in the bundle p | 2 → 22001✗; 2 → 16229✗; 2 → 6595✗; 4 → 37019✗ | pow k=1.48 | 2.64 | 3 |  |
| r2d_ugp_electromagnetism | 2 | number of problems in the bundle p | 2 → 26020✗; 2 → 2564✗; 2 → 10370✗; 4 → 34259✗ | pow k=1.95 | 3.04 | 3 |  |
| r2d_ugp_atomic | 2 | number of problems in the bundle p | 2 → 11830✗; 3 → 11144✗; 3 → 14640✗; 4 → 30815✗ | pow k=1.26 | 3.54 | 4 |  |
| r2_resistor_sp | 1,2 | number of resistors N | 14 → 2450✓; 32 → 2963✓; 400 → 103143✂; 400 → 75488✂° | pow k=1.15 | 115 | 116 |  |
| r2_ladder_mesh | 2 | number of loops N | 6 → 17858✓; 6 → 32284✓; 6 → 33075✓; 12 → 49846✓ | lin a=5632 b=3684 | 3.9 | 4 |  |
| r2_rc_switching | 2 | number of switching intervals N | 3 → 44544✓; 3 → 23779✓; 10 → 48505✓; 24 → 52815✓ | lin a=33528 b=888 | -15.2 | 3 | below grid |
| r2_thin_lenses | 1,2 | number of lenses N | 10 → 2807✓; 24 → 7265✓; 60 → 13616✓; 60 → 11734✓ | lin a=1743 b=185 | 98.8 | 60 | above grid |
| r2_layer_refraction | 2 | number of layers N | 4 → 24403✓; 4 → 31275✓; 12 → 36341✓; 30 → 63935✂ | lin a=21599 b=1391 | -1.15 | 4 | below grid |
| r2_gas_cycle | 2 | number of processes N | 8 → 33409✓; 11 → 29043✓; 11 → 27186✓; 16 → 29570✓ | prop | 8.09 | 8 |  |
| r2_calorimetry | 2 | number of bodies N | 10 → 12022✓; 22 → 21689✓; 22 → 23528✓; 24 → 21356✓ | lin a=4598 b=772 | 20 | 20 |  |
| r2_level_mean_energy | 2 | number of levels N | 14 → 34806✓; 34 → 20061✓; 34 → 24569✓; 34 → 25676✓ | prop | 33.9 | 34 |  |
| r2_hydrogenlike_lines | 2 | number of transitions K | 12 → 13239✓°; 28 → 14997✓; 28 → 17098✓; 32 → 21736✓° | lin a=8682 b=323 | 35 | 35 |  |
| r2_box_states | 2 | energy bound E_max in units of E1 (actual value p minus 0..9) | 80 → 5248✓; 200 → 15401✓; 250 → 12067✓; 250 → 11164✓ | lin a=3380 b=39 | 427 | 430 |  |
| r2_cart_collisions | 2 | number of collisions K | 8 → 7220✓; 18 → 8612✓; 100 → 46058✓; 100 → 34286✓ | lin a=3182 b=369 | 45.5 | 46 |  |
| r2_friction_track | 2 | number of segments N | 10 → 14999✓; 26 → 18668✗; 32 → 30813✓; 32 → 31336✓ | lin a=6305 b=706 | 19.4 | 19 |  |
| r2_composite_inertia | 2 | number of parts N | 14 → 6516✓; 36 → 9105✓; 120 → 21523✓; 120 → 28644✗ | lin a=3386 b=180 | 92.2 | 92 |  |
| r2_point_charges | 2 | number of charges N | 2 → 32484✓; 2 → 40748✓; 8 → 50346✓°; 20 → 52509✓ | lin a=36958 b=883 | -19.2 | 2 | below grid |
| r2_parallel_wires | 2 | number of wires N | 5 → 13603✓; 5 → 18779✓; 8 → 24127✓; 20 → 42870✓ | lin a=8190 b=1753 | 6.74 | 7 |  |
| r2_decay_chain | 2 | chain length N | 2 → 32187✓; 2 → 32998✓; 4 → 65329✂; 7 → 71678✂ | lin a=20277 b=8072 | -0.0343 | 2 | below grid |
| r2_velocity_addition | 2 | number of frames N | 10 → 2973✓; 28 → 8764✓; 61 → 11420✓; 61 → 23605✓ | lin a=451 b=281 | 69.6 | 70 |  |
| r2_doppler_cases | 2 | number of cases K | 12 → 11524✓; 32 → 18287✓°; 37 → 18031✓°; 37 → 16052✓° | lin a=9055 b=235 | 46.7 | 47 |  |
| r2_pipeline_bernoulli | 2 | number of sections N | 3 → 20774✓; 3 → 7824✓; 12 → 48533✓; 30 → 61919✂ | lin a=13598 b=1764 | 3.63 | 4 |  |
| r2_composite_wall | 2 | number of layers N | 2 → 4214✓; 2 → 7529✓; 15 → 25556✓; 40 → 26899✓ | lin a=7840 b=557 | 21.8 | 22 |  |
| r3_inverse | 3 | matrix size n | 4 → 4970✓; 5 → 5194✓; 9 → 26654✓; 9 → 59370✗ | pow k=2.81 | 7.16 | 7 |  |
| r3_rank | 3 | matrix size n | 6 → 4857✓; 8 → 10226✓; 10 → 18168✓; 10 → 15889✓ | pow k=2.44 | 10.7 | 11 |  |
| r3_eigen | 3 | matrix size n | 3 → 724✓; 3 → 900✓; 4 → 29057✓; 5 → 31795✓ | pow k=7.91 | 4.37 | 4 |  |
| r3_charpoly | 3 | matrix size n | 4 → 4463✓; 5 → 5899✓; 8 → 70157✂; 8 → 78754✂ | pow k=4.37 | 6.01 | 6 |  |
| r3_lu | 3 | matrix size n | 5 → 4443✓; 7 → 7789✓; 10 → 22949✓°; 10 → 18995✓ | pow k=2.29 | 9.96 | 10 |  |
| r3_plu | 3 | matrix size n | 5 → 5696✓; 7 → 11635✓; 9 → 16411✓; 9 → 13634✓ | pow k=1.61 | 10.5 | 9 | above grid |
| r3_solve | 3 | matrix size n | 5 → 2704✓; 7 → 6313✓; 10 → 17522✓; 10 → 24492✓ | pow k=2.98 | 9.96 | 10 |  |
| r3_nullspace | 3 | number of columns n | 6 → 4616✓; 8 → 12137✓; 9 → 15884✓; 9 → 11683✓ | pow k=2.69 | 10.2 | 10 |  |
| r3_rref | 3 | number of rows m (columns m+2) | 4 → 3027✓; 6 → 9214✓; 8 → 26029✗; 8 → 16098✗ | pow k=2.76 | 7.94 | 8 |  |
| r3_power | 3 | matrix size n (power 4) | 3 → 2397✓; 5 → 8360✓; 7 → 25703✗; 7 → 14650✓ | pow k=2.47 | 7.09 | 7 |  |
| r3_gram_schmidt | 3 | number of vectors k (in R^(k+1)) | 3 → 1661✓; 4 → 6904✓; 5 → 9689✓; 5 → 11481✓ | pow k=3.53 | 5.86 | 6 |  |
| r3_projection | 3 | number of spanning vectors k (in R^(k+2)) | 3 → 2832✓; 4 → 4637✓; 7 → 27674✓; 7 → 27576✓ | pow k=2.80 | 6.31 | 6 |  |
| r3_least_squares | 3 | number of unknowns n (n+2 equations) | 3 → 1917✓; 4 → 4968✓; 6 → 13416✓; 6 → 14965✓ | pow k=2.84 | 6.73 | 7 |  |
| r3_adjugate | 3 | matrix size n | 4 → 10280✓; 5 → 14408✓; 6 → 14720✓; 6 → 13799✓ | lin a=3876 b=1795 | 8.98 | 8 |  |
| r3_jordan | 3 | matrix size n | 3 → 1935✓; 5 → 18377✓; 5 → 6362✓; 5 → 5716✓ | pow k=2.95 | 6.62 | 7 |  |
| r3_smith | 3 | matrix size n | 4 → 5423✓; 6 → 21870✓; 6 → 14731✓; 6 → 27783✓ | pow k=3.31 | 5.93 | 6 |  |
| r3_minpoly | 3 | matrix size n | 3 → 3114✓; 5 → 5639✓; 8 → 18285✗; 8 → 10554✓ | pow k=1.55 | 10.3 | 8 | above grid |
| r3_signature | 3 | number of variables n | 5 → 3589✓; 7 → 21582✓; 7 → 24466✓; 7 → 22865✓ | pow k=5.51 | 6.83 | 7 |  |
| r3_cholesky | 3 | matrix size n | 5 → 3379✓; 7 → 4924✓; 10 → 9116✓; 10 → 7229✓ | pow k=1.28 | 20.4 | 10 | above grid |
| r3_coords | 3 | dimension n | 5 → 2760✓; 7 → 9584✓; 9 → 13656✓; 9 → 18012✓ | pow k=2.91 | 9.61 | 10 |  |
| r3_traces | 3 | matrix size n (powers 1..4) | 4 → 5460✓; 5 → 13123✓; 6 → 12557✓; 6 → 9977✓ | pow k=1.62 | 8.09 | 8 |  |
| r3_subspaces | 3 | dimension n | 4 → 7524✓; 6 → 13065✓; 8 → 19049✓; 8 → 25721✓ | pow k=1.57 | 7.58 | 8 |  |
| r3_change_basis | 3 | matrix size n | 3 → 3476✓; 4 → 9007✓; 5 → 12874✓; 5 → 10743✓ | pow k=2.33 | 6.13 | 6 |  |
| r3_qr | 3 | matrix size n | 3 → 3241✓; 4 → 4318✓; 7 → 19319✓; 7 → 23738✓ | pow k=2.37 | 6.92 | 7 |  |
| r3_chain_trace | 3 | number of 3×3 matrices K | 4 → 3471✓; 6 → 4045✓; 62 → 29970✓; 62 → 49501✗ | lin a=609 b=631 | 30.7 | 31 |  |
| r3_gram_det | 3 | number of vectors k (in R^(k+1)) | 4 → 4191✓; 5 → 12779✓; 5 → 9206✓; 5 → 9792✓ | pow k=4.11 | 5.85 | 6 |  |
| r3_svd | 3 | matrix size n | 3 → 1578✓; 4 → 7060✓; 5 → 10229✓; 5 → 9982✓ | pow k=3.53 | 5.91 | 6 |  |

Step-3 candidates and generators excluded during calibration:

| Generator | Rungs | Value | Reason | In step 3 |
|---|---|---|---|---|
| la_det_e4 | 1,3,4 | 6 | n=6: 15,514 and 17,661 tok.; n=7 with ~n^3 growth would give ~26k | yes |
| bio_gc | 1,4 | 380 | calibration is bimodal (300 nt -> 5.1-5.5k, 400 nt -> 43k); earlier 4 runs of this model at 372 nt: median 20,227, CV 0.19 | yes |
| r1d_sara_tax | 1 | 16 | calibration: lin a=2104 b=820, p*≈21.8 | yes |
| r1d_finmath | 1 | 12 | calibration: lin a=10565 b=495, p*≈19.1 | yes |
| r1d_zebra | 1 | 6 | calibration: pow k=6.14, p*≈6.03 | yes |
| r1d_calendar | 1 | 50 | calibration: lin a=3702 b=325, p*≈50.1 | yes |
| r1d_shortest_paths | 1 | 44 | calibration: pow k=1.27, p*≈44.9 | yes |
| r1_crypto_dh | 1 | 809 | calibration: pow k=1.79, p*≈755 | yes |
| r1_crypto_vigenere | 1 | 80 | calibration: lin a=4532 b=189, p*≈81.9 | yes |
| r1_crypto_rsa | 1 | 30 | calibration: lin a=3979 b=476, p*≈33.7 | yes |
| r1_cal_weekday | 1 | 64 | calibration: lin a=1510 b=289, p*≈63.9 | yes |
| r1_cal_roman | 1 | 160 | calibration: lin a=1385 b=70, p*≈267 | yes |
| r1_music_just | 1 | 61 | calibration: lin a=2266 b=289, p*≈61.4 | yes |
| r1_nt_order | 1 | 18 | calibration: pow k=1.33, p*≈17.7 | yes |
| r1_cs_stack | 1 | 450 | calibration: lin a=1455 b=41, p*≈448 | yes |
| r1_geom_polygon | 1 | 183 | calibration: lin a=446 b=107, p*≈183 | yes |
| r1_bio_translation | 1 | 780 | calibration: pow k=1.08, p*≈780 | yes |
| r1_gen_selection | 1 | 10 | calibration: lin a=10010 b=1038, p*≈9.63 | yes |
| r1_chem_mixture | 1 | 5 | calibration: lin a=580 b=3763, p*≈5.16 | yes |
| r1_chem_chain | 1 | 14 | calibration: prop, p*≈13.7 | yes |
| r1_chem_buffer | 1 | 91 | calibration: lin a=1440 b=203, p*≈91.4 | yes |
| r1_fin_loan | 1 | 84 | calibration: lin a=961 b=227, p*≈83.8 | yes |
| r1_fin_irr | 1 | 4 | calibration: lin a=5680 b=3315, p*≈4.32 | yes |
| r1_econ_cournot | 1 | 176 | calibration: lin a=2699 b=98, p*≈176 | yes |
| r1_econ_dwl | 1 | 120 | calibration: lin a=9566 b=60, p*≈175 | yes |
| r1_ling_numerals | 1 | 21 | calibration: prop, p*≈20.8 | no — length does not grow with p: 3.7-5.8k at p = 6-25 |
| r1_ling_alphabet | 1 | 79 | calibration: lin a=1256 b=236, p*≈79.5 | yes |
| r1_stat_ols | 1 | 150 | calibration: lin a=6247 b=86, p*≈160 | yes |
| r2d_tqa_mechanics | 2 | 4 | calibration: pow k=2.58, p*≈4.05 | yes |
| r2d_tqa_modern | 2 | 5 | calibration: pow k=1.06, p*≈5.41 | no — TheoremQA modern: 0/3 correct at p = 4-5 |
| r2d_tqa_thermal | 2 | 2 | calibration: prop, p*≈2.18 | yes |
| r2d_ugp_thermodynamics | 2 | 3 | calibration: prop, p*≈3.13 | no — UGPhysics: 1/4 correct; reference answers rely on unstated assumptions |
| r2d_ugp_quantum | 2 | 4 | calibration: pow k=2.58, p*≈4.1 | no — UGPhysics: 1/4 correct (only at p = 2) |
| r2d_ugp_optics | 2 | 3 | calibration: pow k=1.48, p*≈2.64 | no — UGPhysics: 0/4 correct; under-specified problem statements |
| r2d_ugp_electromagnetism | 2 | 3 | calibration: pow k=1.95, p*≈3.04 | no — UGPhysics: 0/4 correct; reference treats coil as long solenoid contrary to statement |
| r2d_ugp_atomic | 2 | 4 | calibration: pow k=1.26, p*≈3.54 | no — UGPhysics: 0/4 correct; disputed reference (NaCl: 2a instead of 2*d111) |
| r2_resistor_sp | 1,2 | 116 | calibration: pow k=1.15, p*≈115 | yes |
| r2_ladder_mesh | 2 | 4 | calibration: lin a=5632 b=3684, p*≈3.9 | yes |
| r2_rc_switching | 2 | 3 | calibration: lin a=33528 b=888, p*≈-15.2 | no — already at minimum p = 3: 23.8 and 44.5k; at p = 10-24: 48-53k |
| r2_thin_lenses | 1,2 | 60 | calibration: lin a=1743 b=185, p*≈98.8 | yes |
| r2_layer_refraction | 2 | 4 | calibration: lin a=21599 b=1391, p*≈-1.15 | yes |
| r2_gas_cycle | 2 | 8 | calibration: prop, p*≈8.09 | no — 27-33k at p = 8-16, length barely depends on p |
| r2_calorimetry | 2 | 20 | calibration: lin a=4598 b=772, p*≈20 | yes |
| r2_level_mean_energy | 2 | 34 | calibration: prop, p*≈33.9 | yes |
| r2_hydrogenlike_lines | 2 | 35 | calibration: lin a=8682 b=323, p*≈35 | yes |
| r2_box_states | 2 | 430 | calibration: lin a=3380 b=39, p*≈427 | yes |
| r2_cart_collisions | 2 | 46 | calibration: lin a=3182 b=369, p*≈45.5 | yes |
| r2_friction_track | 2 | 19 | calibration: lin a=6305 b=706, p*≈19.4 | yes |
| r2_composite_inertia | 2 | 92 | calibration: lin a=3386 b=180, p*≈92.2 | yes |
| r2_point_charges | 2 | 2 | calibration: lin a=36958 b=883, p*≈-19.2 | no — already at minimum p = 2: 32.5 and 40.7k |
| r2_parallel_wires | 2 | 7 | calibration: lin a=8190 b=1753, p*≈6.74 | yes |
| r2_decay_chain | 2 | 2 | calibration: lin a=20277 b=8072, p*≈-0.0343 | no — already at minimum p = 2: 32.2 and 33.0k |
| r2_velocity_addition | 2 | 70 | calibration: lin a=451 b=281, p*≈69.6 | yes |
| r2_doppler_cases | 2 | 47 | calibration: lin a=9055 b=235, p*≈46.7 | yes |
| r2_pipeline_bernoulli | 2 | 4 | calibration: lin a=13598 b=1764, p*≈3.63 | yes |
| r2_composite_wall | 2 | 8 | 2 layers -> 4-7k, 15-40 layers -> 26-27k; fit (22) would give ~26k | yes |
| r3_inverse | 3 | 7 | calibration: pow k=2.81, p*≈7.16 | yes |
| r3_rank | 3 | 11 | calibration: pow k=2.44, p*≈10.7 | yes |
| r3_eigen | 3 | 4 | calibration: pow k=7.91, p*≈4.37 | no — jump: n = 3 -> 0.7-0.9k, n = 4-5 -> 29-32k |
| r3_charpoly | 3 | 6 | calibration: pow k=4.37, p*≈6.01 | yes |
| r3_lu | 3 | 10 | calibration: pow k=2.29, p*≈9.96 | yes |
| r3_plu | 3 | 9 | calibration: pow k=1.61, p*≈10.5 | yes |
| r3_solve | 3 | 10 | calibration: pow k=2.98, p*≈9.96 | yes |
| r3_nullspace | 3 | 10 | calibration: pow k=2.69, p*≈10.2 | yes |
| r3_rref | 3 | 8 | calibration: pow k=2.76, p*≈7.94 | yes |
| r3_power | 3 | 7 | calibration: pow k=2.47, p*≈7.09 | yes |
| r3_gram_schmidt | 3 | 6 | calibration: pow k=3.53, p*≈5.86 | yes |
| r3_projection | 3 | 6 | calibration: pow k=2.80, p*≈6.31 | yes |
| r3_least_squares | 3 | 7 | calibration: pow k=2.84, p*≈6.73 | yes |
| r3_adjugate | 3 | 8 | calibration: lin a=3876 b=1795, p*≈8.98 | yes |
| r3_jordan | 3 | 7 | calibration: pow k=2.95, p*≈6.62 | yes |
| r3_smith | 3 | 6 | calibration: pow k=3.31, p*≈5.93 | yes |
| r3_minpoly | 3 | 8 | calibration: pow k=1.55, p*≈10.3 | yes |
| r3_signature | 3 | 7 | calibration: pow k=5.51, p*≈6.83 | yes |
| r3_cholesky | 3 | 10 | calibration: pow k=1.28, p*≈20.4 | no — at upper grid bound (n = 10): 7.2-9.1k; ~n^1.1 growth |
| r3_coords | 3 | 10 | calibration: pow k=2.91, p*≈9.61 | yes |
| r3_traces | 3 | 8 | calibration: pow k=1.62, p*≈8.09 | yes |
| r3_subspaces | 3 | 8 | calibration: pow k=1.57, p*≈7.58 | yes |
| r3_change_basis | 3 | 6 | calibration: pow k=2.33, p*≈6.13 | yes |
| r3_qr | 3 | 7 | calibration: pow k=2.37, p*≈6.92 | yes |
| r3_chain_trace | 3 | 31 | calibration: lin a=609 b=631, p*≈30.7 | yes |
| r3_gram_det | 3 | 6 | calibration: pow k=4.11, p*≈5.85 | yes |
| r3_svd | 3 | 6 | calibration: pow k=3.53, p*≈5.91 | yes |

## 6. Main selection (step 3)

Filters: median length in [10,000; 25,000], CV = sample std / mean <= 0.25, at most 20% wrong runs (at most 1 of 5). Borderline candidates (3/5 correct or CV within +/-0.05 of the threshold) received additional runs up to 8.

Memorization flag: mean pairwise cosine similarity of solutions to the same task. A solution vector is the mean of centered window vectors (`Qwen3-Embedding-4B` via OpenRouter, windows 2048/1024, centered across all windows of all candidates — `vectorize.py` scheme). Flagged above rung median + 3*MAD. Limitation: on rungs 1–3 this threshold exceeded 1 (median similarity 0.90–0.96 with wide spread), so the flag is unreachable and uninformative there; it only operates on rung 4. Direct familiarity inspection via CoT is in Section 6a.

- ladder_rung_1: 71 candidates, passed 54, borderline 18
- ladder_rung_2: 61 candidates, passed 31, borderline 12
- ladder_rung_3: 72 candidates, passed 45, borderline 9
- ladder_rung_4: 45 candidates, passed 23, borderline 7

| Rung | Candidate | p | Runs | Median, tok. | CV | Correct | >60k | No ANSWER | Similarity | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bio_gc | 380 | 5 | 7483 | 0.28 | 5/5 | 0 | 0 | 0.957 | no: median 7483 outside [10000, 25000]; CV 0.28 > 0.25 |
| 1 | bio_gc | 540 | 5 | 12679 | 0.75 | 5/5 | 0 | 0 | — | no: CV 0.75 > 0.25 |
| 1 | bio_gc | 540 | 5 | 15241 | 0.46 | 4/5 | 0 | 0 | — | no: CV 0.46 > 0.25 |
| 1 | la_det_e4 | 6 | 5 | 15601 | 0.19 | 5/5 | 0 | 0 | 0.750 | passed |
| 1 | la_det_e4 | 6 | 5 | 12287 | 0.28 | 4/5 | 0 | 0 | — | borderline |
| 1 | la_det_e4 | 6 | 5 | 15811 | 0.26 | 5/5 | 0 | 0 | — | borderline |
| 1 | r1_bio_translation | 780 | 5 | 24054 | 0.06 | 5/5 | 0 | 0 | 0.976 | passed |
| 1 | r1_bio_translation | 650 | 5 | 18138 | 0.15 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_bio_translation | 650 | 5 | 22574 | 0.15 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_cal_roman | 160 | 8 | 12304 | 0.27 | 5/8 | 0 | 6 | 0.986 | no: CV 0.27 > 0.25; correct 5/8 |
| 1 | r1_cal_weekday | 64 | 5 | 18244 | 0.17 | 5/5 | 0 | 3 | 0.922 | passed |
| 1 | r1_cal_weekday | 64 | 5 | 23151 | 0.28 | 5/5 | 0 | 3 | — | borderline |
| 1 | r1_cal_weekday | 64 | 5 | 15086 | 0.25 | 5/5 | 0 | 2 | — | passed |
| 1 | r1_chem_buffer | 91 | 5 | 18432 | 0.17 | 5/5 | 0 | 5 | 0.944 | passed |
| 1 | r1_chem_buffer | 91 | 5 | 23015 | 0.09 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_chem_buffer | 91 | 5 | 20566 | 0.06 | 5/5 | 0 | 2 | — | passed |
| 1 | r1_chem_chain | 14 | 5 | 31275 | 0.32 | 5/5 | 0 | 0 | 0.970 | no: median 31275 outside [10000, 25000]; CV 0.32 > 0.25 |
| 1 | r1_chem_mixture | 5 | 8 | 17782 | 0.23 | 8/8 | 0 | 0 | 0.959 | passed |
| 1 | r1_chem_mixture | 5 | 5 | 22085 | 0.22 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_chem_mixture | 5 | 5 | 16561 | 0.23 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_crypto_dh | 809 | 5 | 39643 | 0.05 | 5/5 | 0 | 0 | 0.978 | no: median 39643 outside [10000, 25000] |
| 1 | r1_crypto_dh | 701 | 5 | 19223 | 0.19 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_crypto_dh | 701 | 5 | 13630 | 0.20 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_crypto_rsa | 30 | 8 | 18145 | 0.59 | 8/8 | 0 | 1 | 0.867 | no: CV 0.59 > 0.25 |
| 1 | r1_crypto_vigenere | 80 | 5 | 16004 | 0.18 | 5/5 | 0 | 0 | 0.965 | passed |
| 1 | r1_crypto_vigenere | 80 | 5 | 17481 | 0.30 | 4/5 | 0 | 0 | — | borderline |
| 1 | r1_crypto_vigenere | 80 | 5 | 21921 | 0.22 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_cs_stack | 450 | 5 | 14780 | 0.18 | 5/5 | 0 | 0 | 0.973 | passed |
| 1 | r1_cs_stack | 490 | 5 | 16339 | 0.18 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_cs_stack | 490 | 5 | 17000 | 0.22 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_econ_cournot | 176 | 5 | 21259 | 0.08 | 5/5 | 0 | 0 | 0.950 | passed |
| 1 | r1_econ_cournot | 150 | 5 | 21006 | 0.17 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_econ_cournot | 150 | 5 | 20578 | 0.17 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_econ_dwl | 120 | 8 | 14208 | 0.21 | 7/8 | 0 | 0 | 0.932 | passed |
| 1 | r1_econ_dwl | 120 | 5 | 18132 | 0.14 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_econ_dwl | 120 | 5 | 14206 | 0.06 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_fin_irr | 4 | 5 | 20130 | 0.51 | 5/5 | 0 | 0 | 0.944 | no: CV 0.51 > 0.25 |
| 1 | r1_fin_loan | 84 | 5 | 17996 | 0.13 | 5/5 | 0 | 0 | 0.975 | passed |
| 1 | r1_fin_loan | 84 | 5 | 16516 | 0.04 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_fin_loan | 84 | 5 | 17720 | 0.15 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_gen_selection | 10 | 5 | 19058 | 0.16 | 5/5 | 0 | 0 | 0.956 | passed |
| 1 | r1_gen_selection | 10 | 5 | 14021 | 0.24 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_gen_selection | 10 | 5 | 23330 | 0.17 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_geom_polygon | 183 | 8 | 22402 | 0.16 | 8/8 | 0 | 0 | 0.857 | passed |
| 1 | r1_geom_polygon | 151 | 5 | 17008 | 0.21 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_geom_polygon | 151 | 5 | 15262 | 0.23 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_ling_alphabet | 79 | 5 | 19821 | 0.16 | 5/5 | 0 | 1 | 0.983 | passed |
| 1 | r1_ling_alphabet | 79 | 5 | 20834 | 0.08 | 4/5 | 0 | 2 | — | passed |
| 1 | r1_ling_alphabet | 79 | 5 | 21090 | 0.12 | 4/5 | 0 | 0 | — | passed |
| 1 | r1_music_just | 61 | 8 | 18189 | 0.31 | 8/8 | 0 | 0 | 0.838 | no: CV 0.31 > 0.25 |
| 1 | r1_music_just | 61 | 5 | 17460 | 0.14 | 4/5 | 0 | 1 | — | passed |
| 1 | r1_music_just | 61 | 5 | 17658 | 0.20 | 4/5 | 0 | 1 | — | passed |
| 1 | r1_nt_order | 18 | 5 | 13500 | 0.16 | 4/5 | 0 | 2 | 0.975 | passed |
| 1 | r1_nt_order | 20 | 5 | 10094 | 0.17 | 4/5 | 0 | 0 | — | passed |
| 1 | r1_nt_order | 20 | 5 | 14717 | 0.17 | 4/5 | 0 | 0 | — | passed |
| 1 | r1_stat_ols | 150 | 5 | 24134 | 0.11 | 5/5 | 0 | 0 | 0.946 | passed |
| 1 | r1_stat_ols | 108 | 5 | 16422 | 0.17 | 5/5 | 0 | 0 | — | passed |
| 1 | r1_stat_ols | 108 | 5 | 16871 | 0.07 | 5/5 | 0 | 0 | — | passed |
| 1 | r1d_calendar | 50 | 5 | 16912 | 0.16 | 5/5 | 0 | 5 | 0.968 | passed |
| 1 | r1d_calendar | 50 | 5 | 19952 | 0.25 | 4/5 | 0 | 4 | — | passed |
| 1 | r1d_calendar | 50 | 5 | 18503 | 0.23 | 4/5 | 0 | 5 | — | passed |
| 1 | r1d_finmath | 12 | 5 | 15423 | 0.25 | 0/5 | 0 | 3 | 0.952 | no: CV 0.25 > 0.25; correct 0/5 |
| 1 | r1d_sara_tax | 16 | 5 | 20867 | 0.08 | 0/5 | 0 | 5 | 0.989 | no: correct 0/5 |
| 1 | r1d_shortest_paths | 44 | 5 | 15577 | 0.16 | 4/5 | 0 | 0 | 0.968 | passed |
| 1 | r1d_shortest_paths | 44 | 5 | 16479 | 0.11 | 5/5 | 0 | 0 | — | passed |
| 1 | r1d_shortest_paths | 44 | 5 | 16867 | 0.21 | 4/5 | 0 | 1 | — | passed |
| 1 | r1d_zebra | 6 | 5 | 9821 | 0.52 | 5/5 | 0 | 0 | 0.981 | no: median 9821 outside [10000, 25000]; CV 0.52 > 0.25 |
| 1 | r2_resistor_sp | 116 | 5 | 15675 | 0.49 | 4/5 | 0 | 0 | 0.836 | no: CV 0.49 > 0.25 |
| 1 | r2_thin_lenses | 60 | 5 | 10844 | 0.20 | 5/5 | 0 | 0 | 0.943 | passed |
| 1 | r2_thin_lenses | 120 | 5 | 12374 | 0.14 | 5/5 | 0 | 0 | — | passed |
| 1 | r2_thin_lenses | 120 | 5 | 15142 | 0.20 | 5/5 | 0 | 0 | — | passed |
| 2 | r2_box_states | 430 | 8 | 18316 | 0.20 | 8/8 | 0 | 0 | 0.849 | passed |
| 2 | r2_box_states | 430 | 5 | 19430 | 0.15 | 5/5 | 0 | 0 | — | passed |
| 2 | r2_box_states | 430 | 5 | 20337 | 0.21 | 5/5 | 0 | 0 | — | passed |
| 2 | r2_box_states | 430 | 5 | 18734 | 0.15 | 5/5 | 0 | 0 | — | passed |
| 2 | r2_calorimetry | 20 | 5 | 19160 | 0.36 | 5/5 | 0 | 0 | 0.949 | no: CV 0.36 > 0.25 |
| 2 | r2_calorimetry | 18 | 5 | 18648 | 0.24 | 5/5 | 0 | 0 | — | passed |
| 2 | r2_calorimetry | 18 | 5 | 13719 | 0.13 | 5/5 | 0 | 0 | — | passed |
| 2 | r2_calorimetry | 18 | 5 | 19635 | 0.12 | 4/5 | 0 | 0 | — | passed |
| 2 | r2_cart_collisions | 46 | 5 | 25069 | 0.18 | 5/5 | 0 | 0 | 0.968 | no: median 25069 outside [10000, 25000] |
| 2 | r2_cart_collisions | 40 | 5 | 25914 | 0.48 | 4/5 | 1 | 3 | 0.946 | no: median 25914 outside [10000, 25000]; CV 0.48 > 0.25 |
| 2 | r2_cart_collisions | 36 | 5 | 23007 | 0.20 | 5/5 | 0 | 3 | — | passed |
| 2 | r2_cart_collisions | 36 | 5 | 19526 | 0.16 | 4/5 | 0 | 0 | — | passed |
| 2 | r2_cart_collisions | 36 | 5 | 19591 | 0.23 | 5/5 | 0 | 1 | — | passed |
| 2 | r2_composite_inertia | 92 | 5 | 38307 | 0.29 | 5/5 | 0 | 0 | 0.897 | no: median 38307 outside [10000, 25000]; CV 0.29 > 0.25 |
| 2 | r2_composite_inertia | 52 | 5 | 14081 | 0.21 | 5/5 | 0 | 0 | — | passed |
| 2 | r2_composite_inertia | 52 | 5 | 13975 | 0.28 | 5/5 | 0 | 0 | — | borderline |
| 2 | r2_composite_inertia | 52 | 5 | 15855 | 0.13 | 5/5 | 0 | 0 | — | passed |
| 2 | r2_composite_wall | 8 | 8 | 14268 | 0.25 | 8/8 | 0 | 0 | 0.939 | accepted near-threshold (CV 0.25 > 0.25) |
| 2 | r2_composite_wall | 8 | 5 | 10457 | 0.49 | 4/5 | 0 | 0 | 0.896 | no: CV 0.49 > 0.25 |
| 2 | r2_doppler_cases | 47 | 5 | 19607 | 0.07 | 5/5 | 0 | 3 | 0.947 | passed |
| 2 | r2_doppler_cases | 47 | 5 | 17776 | 0.17 | 5/5 | 0 | 2 | — | passed |
| 2 | r2_doppler_cases | 47 | 5 | 19816 | 0.09 | 5/5 | 0 | 3 | — | passed |
| 2 | r2_doppler_cases | 47 | 5 | 20144 | 0.11 | 5/5 | 0 | 4 | — | passed |
| 2 | r2_friction_track | 19 | 5 | 18272 | 0.17 | 5/5 | 0 | 0 | 0.935 | passed |
| 2 | r2_friction_track | 19 | 5 | 19253 | 0.24 | 5/5 | 0 | 0 | — | passed |
| 2 | r2_friction_track | 19 | 5 | 16190 | 0.36 | 5/5 | 0 | 0 | — | no: CV 0.36 > 0.25 |
| 2 | r2_friction_track | 19 | 5 | 18765 | 0.15 | 5/5 | 0 | 0 | — | passed |
| 2 | r2_hydrogenlike_lines | 35 | 5 | 18857 | 0.17 | 5/5 | 0 | 4 | 0.954 | passed |
| 2 | r2_hydrogenlike_lines | 35 | 5 | 20150 | 0.15 | 5/5 | 0 | 2 | — | passed |
| 2 | r2_hydrogenlike_lines | 35 | 5 | 25890 | 0.16 | 5/5 | 0 | 2 | — | no: median 25890 outside [10000, 25000] |
| 2 | r2_hydrogenlike_lines | 35 | 5 | 19473 | 0.18 | 5/5 | 0 | 1 | — | passed |
| 2 | r2_ladder_mesh | 4 | 8 | 15840 | 0.25 | 7/8 | 0 | 0 | 0.930 | accepted near-threshold (CV 0.25 > 0.25) |
| 2 | r2_ladder_mesh | 4 | 5 | 18847 | 0.40 | 5/5 | 0 | 0 | — | no: CV 0.40 > 0.25 |
| 2 | r2_ladder_mesh | 4 | 5 | 16094 | 0.25 | 5/5 | 0 | 0 | — | borderline |
| 2 | r2_ladder_mesh | 4 | 5 | 17265 | 0.51 | 5/5 | 0 | 0 | — | no: CV 0.51 > 0.25 |
| 2 | r2_layer_refraction | 4 | 5 | 39586 | 0.20 | 5/5 | 0 | 0 | 0.938 | no: median 39586 outside [10000, 25000] |
| 2 | r2_layer_refraction | 2 | 5 | 27412 | 0.21 | 5/5 | 0 | 0 | 0.918 | no: median 27412 outside [10000, 25000] |
| 2 | r2_level_mean_energy | 34 | 5 | 35544 | 0.24 | 5/5 | 0 | 0 | 0.940 | no: median 35544 outside [10000, 25000] |
| 2 | r2_parallel_wires | 7 | 5 | 25520 | 0.06 | 5/5 | 0 | 0 | 0.935 | no: median 25520 outside [10000, 25000] |
| 2 | r2_parallel_wires | 6 | 5 | 36289 | 0.48 | 3/5 | 1 | 0 | 0.878 | no: median 36289 outside [10000, 25000]; CV 0.48 > 0.25; correct 3/5 |
| 2 | r2_parallel_wires | 5 | 5 | 32340 | 0.45 | 4/5 | 1 | 0 | — | no: median 32340 outside [10000, 25000]; CV 0.45 > 0.25 |
| 2 | r2_parallel_wires | 5 | 5 | 22845 | 0.12 | 5/5 | 0 | 0 | — | passed |
| 2 | r2_parallel_wires | 5 | 5 | 33020 | 0.24 | 5/5 | 0 | 0 | — | no: median 33020 outside [10000, 25000] |
| 2 | r2_pipeline_bernoulli | 4 | 5 | 9453 | 0.14 | 5/5 | 0 | 0 | 0.960 | no: median 9453 outside [10000, 25000] |
| 2 | r2_pipeline_bernoulli | 6 | 8 | 19964 | 0.25 | 8/8 | 0 | 0 | 0.930 | accepted near-threshold (CV 0.25 > 0.25) |
| 2 | r2_pipeline_bernoulli | 6 | 5 | 19698 | 0.35 | 5/5 | 0 | 0 | — | no: CV 0.35 > 0.25 |
| 2 | r2_pipeline_bernoulli | 6 | 5 | 20252 | 0.21 | 5/5 | 0 | 0 | — | passed |
| 2 | r2_pipeline_bernoulli | 6 | 5 | 22995 | 0.21 | 5/5 | 0 | 0 | — | passed |
| 2 | r2_resistor_sp | 116 | 5 | 21193 | 0.55 | 0/5 | 0 | 0 | 0.842 | no: CV 0.55 > 0.25; correct 0/5 |
| 2 | r2_thin_lenses | 60 | 5 | 8321 | 0.26 | 5/5 | 0 | 0 | 0.938 | no: median 8321 outside [10000, 25000]; CV 0.26 > 0.25 |
| 2 | r2_thin_lenses | 100 | 5 | 13721 | 0.23 | 5/5 | 0 | 0 | 0.830 | passed |
| 2 | r2_thin_lenses | 120 | 5 | 14157 | 0.22 | 5/5 | 0 | 0 | — | passed |
| 2 | r2_thin_lenses | 120 | 5 | 12796 | 0.89 | 5/5 | 0 | 0 | — | no: CV 0.89 > 0.25 |
| 2 | r2_thin_lenses | 120 | 5 | 13602 | 0.13 | 5/5 | 0 | 0 | — | passed |
| 2 | r2_velocity_addition | 70 | 8 | 19394 | 0.20 | 7/8 | 0 | 1 | 0.795 | passed |
| 2 | r2_velocity_addition | 60 | 5 | 21577 | 0.33 | 4/5 | 0 | 1 | — | no: CV 0.33 > 0.25 |
| 2 | r2_velocity_addition | 60 | 5 | 15483 | 0.33 | 5/5 | 0 | 0 | — | no: CV 0.33 > 0.25 |
| 2 | r2_velocity_addition | 60 | 5 | 16634 | 0.21 | 4/5 | 0 | 1 | — | passed |
| 2 | r2d_tqa_mechanics | 4 | 5 | 10796 | 0.07 | 5/5 | 0 | 1 | 0.974 | passed |
| 2 | r2d_tqa_thermal | 2 | 5 | 4079 | 0.39 | 5/5 | 0 | 0 | 0.959 | no: median 4079 outside [10000, 25000]; CV 0.39 > 0.25 |
| 2 | r2d_tqa_thermal | 5 | 5 | 9465 | 0.30 | 5/5 | 0 | 1 | 0.955 | no: median 9465 outside [10000, 25000]; CV 0.30 > 0.25 |
| 3 | la_det_e4 | 6 | 8 | 21578 | 0.16 | 8/8 | 0 | 0 | 0.772 | passed |
| 3 | la_det_e4 | 6 | 5 | 17303 | 0.22 | 5/5 | 0 | 0 | — | passed |
| 3 | la_det_e4 | 6 | 5 | 23456 | 0.31 | 5/5 | 0 | 0 | — | no: CV 0.31 > 0.25 |
| 3 | r3_adjugate | 8 | 5 | 26290 | 0.22 | 5/5 | 0 | 0 | 0.930 | no: median 26290 outside [10000, 25000] |
| 3 | r3_adjugate | 6 | 5 | 14834 | 0.07 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_adjugate | 6 | 5 | 15541 | 0.62 | 5/5 | 0 | 0 | — | no: CV 0.62 > 0.25 |
| 3 | r3_chain_trace | 31 | 5 | 22869 | 0.32 | 5/5 | 0 | 0 | 0.889 | no: CV 0.32 > 0.25 |
| 3 | r3_chain_trace | 23 | 5 | 21423 | 0.19 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_chain_trace | 23 | 5 | 17209 | 0.20 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_change_basis | 6 | 8 | 15266 | 0.20 | 8/8 | 0 | 0 | 0.890 | passed |
| 3 | r3_change_basis | 6 | 5 | 14779 | 0.20 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_change_basis | 6 | 5 | 17167 | 0.26 | 5/5 | 0 | 1 | — | borderline |
| 3 | r3_charpoly | 6 | 5 | 29779 | 0.31 | 4/5 | 0 | 0 | 0.699 | no: median 29779 outside [10000, 25000]; CV 0.31 > 0.25 |
| 3 | r3_charpoly | 5 | 5 | 3957 | 0.21 | 5/5 | 0 | 0 | — | no: median 3957 outside [10000, 25000] |
| 3 | r3_charpoly | 5 | 5 | 18090 | 0.20 | 3/5 | 0 | 0 | — | borderline |
| 3 | r3_coords | 10 | 5 | 24934 | 0.17 | 5/5 | 0 | 0 | 0.937 | passed |
| 3 | r3_coords | 9 | 5 | 20440 | 0.25 | 5/5 | 0 | 0 | — | borderline |
| 3 | r3_coords | 9 | 5 | 17007 | 0.12 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_gram_det | 6 | 5 | 24708 | 0.16 | 5/5 | 0 | 0 | 0.701 | passed |
| 3 | r3_gram_det | 6 | 5 | 20997 | 0.34 | 5/5 | 0 | 0 | — | no: CV 0.34 > 0.25 |
| 3 | r3_gram_det | 6 | 5 | 16551 | 0.10 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_gram_schmidt | 6 | 5 | 13861 | 0.08 | 5/5 | 0 | 0 | 0.965 | passed |
| 3 | r3_gram_schmidt | 7 | 5 | 20790 | 0.17 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_gram_schmidt | 7 | 5 | 21422 | 0.08 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_inverse | 7 | 5 | 13879 | 0.10 | 5/5 | 0 | 0 | 0.916 | passed |
| 3 | r3_inverse | 7 | 5 | 13188 | 0.22 | 4/5 | 0 | 2 | — | passed |
| 3 | r3_inverse | 7 | 5 | 12370 | 0.16 | 5/5 | 0 | 1 | — | passed |
| 3 | r3_jordan | 7 | 5 | 19309 | 0.18 | 4/5 | 0 | 0 | 0.767 | passed |
| 3 | r3_jordan | 7 | 5 | 31674 | 0.31 | 5/5 | 0 | 0 | — | no: median 31674 outside [10000, 25000]; CV 0.31 > 0.25 |
| 3 | r3_jordan | 7 | 5 | 11288 | 0.32 | 5/5 | 0 | 0 | — | no: CV 0.32 > 0.25 |
| 3 | r3_least_squares | 7 | 5 | 28279 | 0.30 | 5/5 | 0 | 0 | 0.845 | no: median 28279 outside [10000, 25000]; CV 0.30 > 0.25 |
| 3 | r3_least_squares | 6 | 5 | 18005 | 0.30 | 5/5 | 0 | 0 | — | no: CV 0.30 > 0.25 |
| 3 | r3_least_squares | 6 | 5 | 17712 | 0.11 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_lu | 10 | 5 | 18165 | 0.13 | 5/5 | 0 | 1 | 0.930 | passed |
| 3 | r3_lu | 10 | 5 | 19938 | 0.09 | 5/5 | 0 | 2 | — | passed |
| 3 | r3_lu | 10 | 5 | 19908 | 0.19 | 5/5 | 0 | 1 | — | passed |
| 3 | r3_minpoly | 8 | 5 | 34247 | 0.19 | 5/5 | 0 | 0 | 0.717 | no: median 34247 outside [10000, 25000] |
| 3 | r3_minpoly | 7 | 5 | 24964 | 0.39 | 5/5 | 0 | 0 | — | no: CV 0.39 > 0.25 |
| 3 | r3_minpoly | 7 | 5 | 10157 | 0.29 | 4/5 | 0 | 0 | — | borderline |
| 3 | r3_nullspace | 10 | 5 | 15716 | 0.07 | 5/5 | 0 | 0 | 0.957 | passed |
| 3 | r3_nullspace | 10 | 5 | 13948 | 0.08 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_nullspace | 10 | 5 | 16558 | 0.13 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_plu | 9 | 5 | 14428 | 0.41 | 5/5 | 0 | 0 | 0.905 | no: CV 0.41 > 0.25 |
| 3 | r3_power | 7 | 5 | 14271 | 0.09 | 4/5 | 0 | 0 | 0.915 | passed |
| 3 | r3_power | 7 | 5 | 20843 | 0.13 | 5/5 | 0 | 1 | — | passed |
| 3 | r3_power | 7 | 5 | 12305 | 0.17 | 5/5 | 0 | 2 | — | passed |
| 3 | r3_projection | 6 | 5 | 16692 | 0.11 | 5/5 | 0 | 0 | 0.750 | passed |
| 3 | r3_projection | 6 | 5 | 17271 | 0.36 | 5/5 | 0 | 0 | — | no: CV 0.36 > 0.25 |
| 3 | r3_projection | 6 | 5 | 17867 | 0.46 | 5/5 | 0 | 0 | — | no: CV 0.46 > 0.25 |
| 3 | r3_qr | 7 | 8 | 22366 | 0.26 | 8/8 | 0 | 1 | 0.584 | no: CV 0.26 > 0.25 |
| 3 | r3_qr | 6 | 5 | 14366 | 0.16 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_qr | 6 | 5 | 18436 | 0.15 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_rank | 11 | 5 | 13774 | 0.19 | 5/5 | 0 | 0 | 0.958 | passed |
| 3 | r3_rank | 12 | 5 | 14676 | 0.24 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_rank | 12 | 5 | 19372 | 0.18 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_rref | 8 | 5 | 18918 | 0.10 | 5/5 | 0 | 0 | 0.973 | passed |
| 3 | r3_rref | 8 | 5 | 15711 | 0.17 | 1/5 | 0 | 0 | — | no: correct 1/5 |
| 3 | r3_rref | 8 | 5 | 23807 | 0.38 | 4/5 | 0 | 0 | — | no: CV 0.38 > 0.25 |
| 3 | r3_signature | 7 | 5 | 16915 | 0.47 | 5/5 | 0 | 0 | 0.766 | no: CV 0.47 > 0.25 |
| 3 | r3_smith | 6 | 5 | 22435 | 0.16 | 5/5 | 0 | 0 | 0.881 | passed |
| 3 | r3_smith | 6 | 5 | 22500 | 0.07 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_smith | 6 | 5 | 20152 | 0.16 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_solve | 10 | 5 | 16674 | 0.14 | 5/5 | 0 | 0 | 0.951 | passed |
| 3 | r3_solve | 10 | 5 | 18514 | 0.07 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_solve | 10 | 5 | 17967 | 0.07 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_subspaces | 8 | 8 | 24291 | 0.22 | 8/8 | 0 | 0 | 0.963 | passed |
| 3 | r3_subspaces | 7 | 5 | 28585 | 0.18 | 5/5 | 0 | 0 | — | no: median 28585 outside [10000, 25000] |
| 3 | r3_subspaces | 7 | 5 | 20413 | 0.13 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_svd | 6 | 5 | 24883 | 0.44 | 5/5 | 0 | 0 | 0.733 | no: CV 0.44 > 0.25 |
| 3 | r3_traces | 8 | 5 | 18995 | 0.13 | 5/5 | 0 | 0 | 0.921 | passed |
| 3 | r3_traces | 8 | 5 | 22890 | 0.20 | 5/5 | 0 | 0 | — | passed |
| 3 | r3_traces | 8 | 5 | 27172 | 0.51 | 4/5 | 1 | 0 | — | no: median 27172 outside [10000, 25000]; CV 0.51 > 0.25 |
| 4 | la_det_e4 | 6 | 5 | 18563 | 0.12 | 5/5 | 0 | 0 | 0.723 | passed |
| 4 | la_det_e4 | 6 | 5 | 14556 | 0.18 | 5/5 | 0 | 0 | 0.720 | passed |
| 4 | la_det_e4 | 6 | 5 | 17382 | 0.14 | 5/5 | 0 | 0 | 0.857 | passed |
| 4 | la_det_e4 | 6 | 8 | 13240 | 0.24 | 8/8 | 0 | 0 | 0.820 | passed |
| 4 | la_det_e4 | 6 | 5 | 16263 | 0.13 | 5/5 | 0 | 0 | 0.803 | passed |
| 4 | la_det_e4 | 6 | 5 | 15135 | 0.43 | 5/5 | 0 | 0 | 0.814 | no: CV 0.43 > 0.25 |
| 4 | la_det_e4 | 6 | 8 | 15308 | 0.22 | 7/8 | 0 | 0 | 0.782 | passed |
| 4 | la_det_e4 | 6 | 8 | 14949 | 0.18 | 8/8 | 0 | 0 | 0.782 | passed |
| 4 | la_det_e4 | 6 | 5 | 22860 | 0.32 | 5/5 | 0 | 0 | 0.679 | no: CV 0.32 > 0.25 |
| 4 | la_det_e4 | 6 | 8 | 16252 | 0.23 | 8/8 | 0 | 0 | 0.857 | passed |
| 4 | la_det_e4 | 6 | 8 | 16728 | 0.39 | 8/8 | 0 | 0 | 0.703 | no: CV 0.39 > 0.25 |
| 4 | la_det_e4 | 6 | 5 | 21337 | 0.37 | 5/5 | 0 | 0 | 0.738 | no: CV 0.37 > 0.25 |
| 4 | la_det_e4 | 6 | 5 | 16638 | 0.13 | 5/5 | 0 | 0 | 0.644 | passed |
| 4 | la_det_e4 | 6 | 5 | 18824 | 0.07 | 5/5 | 0 | 0 | 0.734 | passed |
| 4 | la_det_e4 | 6 | 5 | 14028 | 0.47 | 5/5 | 0 | 0 | 0.866 | no: CV 0.47 > 0.25 |
| 4 | la_det_e4 | 6 | 8 | 20490 | 0.26 | 8/8 | 0 | 0 | 0.764 | no: CV 0.26 > 0.25 |
| 4 | la_det_e4 | 6 | 5 | 20552 | 0.17 | 4/5 | 0 | 0 | 0.727 | passed |
| 4 | la_det_e4 | 6 | 5 | 17552 | 0.32 | 5/5 | 0 | 0 | 0.730 | no: CV 0.32 > 0.25 |
| 4 | la_det_e4 | 6 | 5 | 18208 | 0.09 | 5/5 | 0 | 0 | 0.781 | passed |
| 4 | la_det_e4 | 6 | 5 | 15781 | 0.19 | 5/5 | 0 | 0 | 0.720 | passed |
| 4 | la_det_e4 | 6 | 5 | 14362 | 0.19 | 5/5 | 0 | 0 | 0.731 | passed |
| 4 | la_det_e4 | 6 | 8 | 17702 | 0.24 | 5/8 | 0 | 0 | 0.705 | no: correct 5/8 |
| 4 | la_det_e4 | 6 | 5 | 15011 | 0.17 | 4/5 | 0 | 0 | 0.824 | passed |
| 4 | la_det_e4 | 6 | 5 | 16244 | 0.16 | 5/5 | 0 | 0 | 0.872 | passed |
| 4 | la_det_e4 | 6 | 5 | 16397 | 0.31 | 5/5 | 0 | 1 | 0.849 | no: CV 0.31 > 0.25 |
| 4 | la_det_e4 | 6 | 5 | 17836 | 0.56 | 5/5 | 0 | 0 | 0.762 | no: CV 0.56 > 0.25 |
| 4 | la_det_e4 | 6 | 5 | 14501 | 0.30 | 5/5 | 0 | 0 | 0.719 | no: CV 0.30 > 0.25 |
| 4 | la_det_e4 | 6 | 5 | 33481 | 0.45 | 4/5 | 1 | 0 | 0.654 | no: median 33481 outside [10000, 25000]; CV 0.45 > 0.25 |
| 4 | la_det_e4 | 6 | 5 | 16310 | 0.40 | 3/5 | 0 | 0 | 0.753 | no: CV 0.40 > 0.25; correct 3/5 |
| 4 | la_det_e4 | 6 | 5 | 16055 | 0.76 | 3/5 | 0 | 0 | 0.721 | no: CV 0.76 > 0.25; correct 3/5 |
| 4 | la_det_e4 | 6 | 5 | 20789 | 0.39 | 5/5 | 0 | 0 | — | no: CV 0.39 > 0.25 |
| 4 | la_det_e4 | 6 | 5 | 19024 | 0.30 | 5/5 | 0 | 0 | — | no: CV 0.30 > 0.25 |
| 4 | la_det_e4 | 6 | 5 | 20603 | 0.30 | 5/5 | 0 | 0 | — | borderline |
| 4 | la_det_e4 | 6 | 5 | 15514 | 0.17 | 5/5 | 0 | 0 | — | passed |
| 4 | la_det_e4 | 6 | 5 | 10070 | 0.37 | 5/5 | 0 | 0 | — | no: CV 0.37 > 0.25 |
| 4 | la_det_e4 | 6 | 5 | 15972 | 0.24 | 5/5 | 0 | 0 | — | passed |
| 4 | la_det_e4 | 6 | 5 | 14516 | 0.23 | 5/5 | 0 | 0 | — | passed |
| 4 | la_det_e4 | 6 | 5 | 19054 | 0.19 | 5/5 | 0 | 0 | — | passed |
| 4 | la_det_e4 | 6 | 5 | 17823 | 0.15 | 3/5 | 0 | 0 | — | borderline |
| 4 | la_det_e4 | 6 | 5 | 16678 | 0.30 | 5/5 | 0 | 0 | — | borderline |
| 4 | la_det_e4 | 6 | 5 | 19508 | 0.15 | 4/5 | 0 | 0 | — | passed |
| 4 | la_det_e4 | 6 | 5 | 20544 | 0.23 | 5/5 | 0 | 0 | — | passed |
| 4 | la_det_e4 | 6 | 5 | 14893 | 0.32 | 5/5 | 0 | 0 | — | no: CV 0.32 > 0.25 |
| 4 | la_det_e4 | 6 | 5 | 15672 | 0.69 | 5/5 | 0 | 0 | — | no: CV 0.69 > 0.25 |
| 4 | la_det_e4 | 6 | 5 | 21253 | 0.25 | 5/5 | 0 | 0 | — | passed |

## 6a. Model familiarity check via chain of thought (CoT)

Goal: check whether a task appeared in pretraining. Structurally, 39 of 40 final tasks are newly generated instances with random parameters and could not appear in pretraining; only the rung-2 mechanics batch comes from a public dataset (TheoremQA, 2023). Across all run CoTs (`cot_check.py`): recall phrases ("I recall", "well-known problem", "answer key", …) and position of first appearance of the reference answer in CoT (fraction of length; a pre-known answer appears before derivation).

| Rung | Task | Source | Runs | Recall phrases | First answer in CoT, fraction of length (median; min) |
|---|---|---|---|---|---|
| 1 | linear_algebra | generator | 5 | 0 | 0.65; 0.36 (found in 5/5) |
| 1 | calendar | generator | 5 | 18: I recall | 0.92; 0.80 (found in 5/5) |
| 1 | chemistry | generator | 8 | 0 | 0.97; 0.85 (found in 8/8) |
| 1 | cryptography | generator | 5 | 5: I recall | 0.53; 0.16 (found in 5/5) |
| 1 | computer_science | generator | 5 | 0 | 0.99; 0.98 (found in 5/5) |
| 1 | economics | generator | 5 | 3: I recall | 0.88; 0.73 (found in 5/5) |
| 1 | finance | generator | 5 | 0 | 0.91; 0.82 (found in 5/5) |
| 1 | genetics | generator | 5 | 0 | 0.67; 0.53 (found in 5/5) |
| 1 | linguistics | generator | 5 | 0 | 0.98; 0.94 (found in 5/5) |
| 1 | algorithms | generator | 5 | 0 | 0.97; 0.97 (found in 4/5) |
| 2 | quantum_mechanics | generator | 8 | 0 | 0.82; 0.64 (found in 8/8) |
| 2 | heat_transfer | generator | 8 | 0 | not found |
| 2 | waves_acoustics | generator | 5 | 0 | not found |
| 2 | mechanics_friction | generator | 5 | 0 | 0.41; 0.34 (found in 5/5) |
| 2 | atomic_physics | generator | 5 | 0 | not found |
| 2 | dc_circuits_mesh | generator | 8 | 0 | 0.64; 0.55 (found in 5/8) |
| 2 | fluid_dynamics | generator | 8 | 1: I recall | 0.99; 0.99 (found in 1/8) |
| 2 | geometric_optics | generator | 5 | 0 | not searched (short answer) |
| 2 | special_relativity | generator | 8 | 0 | 0.66; 0.58 (found in 7/8) |
| 2 | mechanics | dataset | 5 | 10: I recall; answer key | 0.44; 0.34 (found in 3/5) |
| 3 | determinant | generator | 8 | 0 | 0.58; 0.41 (found in 8/8) |
| 3 | change_of_basis | generator | 8 | 0 | 0.99; 0.96 (found in 8/8) |
| 3 | jordan_form | generator | 5 | 0 | 0.95; 0.93 (found in 4/5) |
| 3 | lu | generator | 5 | 0 | 0.95; 0.81 (found in 5/5) |
| 3 | null_space | generator | 5 | 0 | 0.87; 0.82 (found in 5/5) |
| 3 | matrix_power | generator | 5 | 0 | 0.95; 0.72 (found in 4/5) |
| 3 | projection | generator | 5 | 0 | 0.91; 0.85 (found in 5/5) |
| 3 | rref | generator | 5 | 0 | 0.80; 0.65 (found in 5/5) |
| 3 | linear_system | generator | 5 | 0 | 0.96; 0.89 (found in 5/5) |
| 3 | power_traces | generator | 5 | 0 | 0.99; 0.87 (found in 5/5) |
| 4 | determinant_01 | generator | 5 | 0 | not searched (short answer) |
| 4 | determinant_02 | generator | 5 | 0 | not searched (short answer) |
| 4 | determinant_03 | generator | 5 | 0 | 0.57; 0.52 (found in 5/5) |
| 4 | determinant_04 | generator | 5 | 0 | 0.46; 0.32 (found in 5/5) |
| 4 | determinant_05 | generator | 5 | 0 | 0.75; 0.59 (found in 5/5) |
| 4 | determinant_06 | generator | 5 | 0 | 0.55; 0.51 (found in 5/5) |
| 4 | determinant_07 | generator | 8 | 0 | 0.63; 0.41 (found in 8/8) |
| 4 | determinant_08 | generator | 5 | 1: I recall | not searched (short answer) |
| 4 | determinant_09 | generator | 5 | 0 | 0.62; 0.39 (found in 5/5) |
| 4 | determinant_10 | generator | 5 | 0 | 0.61; 0.41 (found in 5/5) |

Total recall phrases: 38.

Context review: in generated tasks, "I recall" refers to general facts ("Jan 1, 2014 was a Wednesday", "123^2 = 15129") or earlier intermediate calculations, not problem recognition; for determinants the answer appears mid-CoT because the model then double-checks it with a second method. The TheoremQA batch contains direct recognition: "I recall a similar problem: 'A carnival ride moves in a circle of radius 5.0 m, period 4.0 s...' answer often is 12.3". This task (rung 2, mechanics) is the only one showing signs of pretraining familiarity.

## 7. Costs

- cloud.ru total: 2,865.13 RUB (calibration 554.30 RUB, selection 2,310.82 RUB) out of a 5,000 RUB limit.
- Of this, estimated from received text (connection drops without usage receipt): 93 requests, 81.71 RUB. Including streams stalled after network drops during calibration: 12 requests, 10.40 RUB (lower bound: actual server-side billing after disconnect is unknown).
- OpenRouter (embeddings): $0.000; tokens: 0.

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
