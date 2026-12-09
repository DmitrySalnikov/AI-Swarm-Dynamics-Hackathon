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
