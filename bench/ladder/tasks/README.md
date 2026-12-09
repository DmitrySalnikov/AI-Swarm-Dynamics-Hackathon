# Semantic-similarity ladder — tasks

10 tasks per rung; each folder contains one file per task (statement, reference answer, check, selection stats).
Length is solution tokens (reasoning + answer) on DeepSeek-V4-Flash (cloud.ru, April release), median over 5–8 runs.

```
ladder
├── rung_1_different_fields/   Rung 1 — distant: different knowledge domains
│   ├── 01_linear_algebra.md                       Determinant of an integer matrix
│   ├── 02_calendar.md                             Day of the week for Gregorian dates
│   ├── 03_chemistry.md                            Salt mixture composition from mass loss
│   ├── 04_cryptography.md                         Vigenere cipher decryption with key
│   ├── 05_computer_science.md                     Stack machine program execution
│   ├── 06_economics.md                            Cournot equilibrium with inactive firms
│   ├── 07_finance.md                              Loan balance with prepayments
│   ├── 08_genetics.md                             Selection in a one-locus model
│   ├── 09_linguistics.md                          Sorting words by an invented alphabet
│   └── 10_algorithms.md                           Shortest paths in a weighted directed graph
├── rung_2_physics_sections/   Rung 2 — medium: physics, different sections
│   ├── 01_quantum_mechanics.md                    Number of states in a cubic box
│   ├── 02_heat_transfer.md                        Heat transfer through a composite wall
│   ├── 03_waves_acoustics.md                      Doppler effect
│   ├── 04_mechanics_friction.md                   Block on a track with friction
│   ├── 05_atomic_physics.md                       Wavelengths of hydrogen-like ions
│   ├── 06_dc_circuits_mesh.md                     Branch current in a ladder circuit
│   ├── 07_fluid_dynamics.md                       Pressure in a pipeline
│   ├── 08_geometric_optics.md                     Image formation in a thin-lens system
│   ├── 09_special_relativity.md                   Relativistic velocity addition
│   └── 10_mechanics.md                            TheoremQA problem batch: mechanics
├── rung_3_linear_algebra_types/   Rung 3 — close: linear algebra, different task types
│   ├── 01_determinant.md                          Determinant of an integer matrix
│   ├── 02_change_of_basis.md                      Operator matrix in a new basis
│   ├── 03_jordan_form.md                          Jordan normal form
│   ├── 04_lu.md                                   LU decomposition
│   ├── 05_null_space.md                           Basis of the matrix null space
│   ├── 06_matrix_power.md                         Matrix power
│   ├── 07_projection.md                           Orthogonal projection onto a subspace
│   ├── 08_rref.md                                 Reduced row echelon form
│   ├── 09_linear_system.md                        Solving a system of linear equations
│   └── 10_power_traces.md                         Traces of matrix powers
└── rung_4_one_template/   Rung 4 — single template: 6x6 determinant, different matrices
    ├── 01_determinant_01.md                       Determinant of an integer matrix
    ├── 02_determinant_02.md                       Determinant of an integer matrix
    ├── 03_determinant_03.md                       Determinant of an integer matrix
    ├── 04_determinant_04.md                       Determinant of an integer matrix
    ├── 05_determinant_05.md                       Determinant of an integer matrix
    ├── 06_determinant_06.md                       Determinant of an integer matrix
    ├── 07_determinant_07.md                       Determinant of an integer matrix
    ├── 08_determinant_08.md                       Determinant of an integer matrix
    ├── 09_determinant_09.md                       Determinant of an integer matrix
    └── 10_determinant_10.md                       Determinant of an integer matrix
```

### Rung 1 — distant: different knowledge domains

| # | File | Task | Parameter | Median, tok. | CV | Correct |
|---|---|---|---|---|---|---|
| 1 | `01_linear_algebra.md` | Determinant of an integer matrix | matrix size n = 6 | 15601 | 0.19 | 5/5 |
| 2 | `02_calendar.md` | Day of the week for Gregorian dates | number of dates = 64 | 18244 | 0.17 | 5/5 |
| 3 | `03_chemistry.md` | Salt mixture composition from mass loss | number of samples = 5 | 17782 | 0.23 | 8/8 |
| 4 | `04_cryptography.md` | Vigenere cipher decryption with key | ciphertext length, letters = 80 | 16004 | 0.18 | 5/5 |
| 5 | `05_computer_science.md` | Stack machine program execution | number of instructions = 450 | 14780 | 0.18 | 5/5 |
| 6 | `06_economics.md` | Cournot equilibrium with inactive firms | number of firms = 176 | 21259 | 0.08 | 5/5 |
| 7 | `07_finance.md` | Loan balance with prepayments | number of months = 84 | 17996 | 0.13 | 5/5 |
| 8 | `08_genetics.md` | Selection in a one-locus model | number of generations = 10 | 19058 | 0.16 | 5/5 |
| 9 | `09_linguistics.md` | Sorting words by an invented alphabet | number of words = 79 | 19821 | 0.16 | 5/5 |
| 10 | `10_algorithms.md` | Shortest paths in a weighted directed graph | number of vertices N = 44 | 15577 | 0.16 | 4/5 |

### Rung 2 — medium: physics, different sections

| # | File | Task | Parameter | Median, tok. | CV | Correct |
|---|---|---|---|---|---|---|
| 1 | `01_quantum_mechanics.md` | Number of states in a cubic box | energy bound E_max in units of E1 (actual value p minus 0..9) = 430 | 18316 | 0.20 | 8/8 |
| 2 | `02_heat_transfer.md` | Heat transfer through a composite wall | number of layers N = 8 | 14268 | 0.25 | 8/8 ⚠ |
| 3 | `03_waves_acoustics.md` | Doppler effect | number of cases K = 47 | 19607 | 0.07 | 5/5 |
| 4 | `04_mechanics_friction.md` | Block on a track with friction | number of segments N = 19 | 18272 | 0.17 | 5/5 |
| 5 | `05_atomic_physics.md` | Wavelengths of hydrogen-like ions | number of transitions K = 35 | 18857 | 0.17 | 5/5 |
| 6 | `06_dc_circuits_mesh.md` | Branch current in a ladder circuit | number of loops N = 4 | 15840 | 0.25 | 7/8 ⚠ |
| 7 | `07_fluid_dynamics.md` | Pressure in a pipeline | number of sections N = 6 | 19964 | 0.25 | 8/8 ⚠ |
| 8 | `08_geometric_optics.md` | Image formation in a thin-lens system | number of lenses N = 100 | 13721 | 0.23 | 5/5 |
| 9 | `09_special_relativity.md` | Relativistic velocity addition | number of frames N = 70 | 19394 | 0.20 | 7/8 |
| 10 | `10_mechanics.md` | TheoremQA problem batch: mechanics | number of problems in the bundle p = 4 | 10796 | 0.07 | 5/5 |

### Rung 3 — close: linear algebra, different task types

| # | File | Task | Parameter | Median, tok. | CV | Correct |
|---|---|---|---|---|---|---|
| 1 | `01_determinant.md` | Determinant of an integer matrix | matrix size n = 6 | 21578 | 0.16 | 8/8 |
| 2 | `02_change_of_basis.md` | Operator matrix in a new basis | matrix size n = 6 | 15266 | 0.20 | 8/8 |
| 3 | `03_jordan_form.md` | Jordan normal form | matrix size n = 7 | 19309 | 0.18 | 4/5 |
| 4 | `04_lu.md` | LU decomposition | matrix size n = 10 | 18165 | 0.13 | 5/5 |
| 5 | `05_null_space.md` | Basis of the matrix null space | number of columns n = 10 | 15716 | 0.07 | 5/5 |
| 6 | `06_matrix_power.md` | Matrix power | matrix size n (power 4) = 7 | 14271 | 0.09 | 4/5 |
| 7 | `07_projection.md` | Orthogonal projection onto a subspace | number of spanning vectors k (in R^(k+2)) = 6 | 16692 | 0.11 | 5/5 |
| 8 | `08_rref.md` | Reduced row echelon form | number of rows m (columns m+2) = 8 | 18918 | 0.10 | 5/5 |
| 9 | `09_linear_system.md` | Solving a system of linear equations | matrix size n = 10 | 16674 | 0.14 | 5/5 |
| 10 | `10_power_traces.md` | Traces of matrix powers | matrix size n (powers 1..4) = 8 | 18995 | 0.13 | 5/5 |

### Rung 4 — single template: 6x6 determinant, different matrices

| # | File | Task | Parameter | Median, tok. | CV | Correct |
|---|---|---|---|---|---|---|
| 1 | `01_determinant_01.md` | Determinant of an integer matrix | matrix size n = 6 | 17382 | 0.14 | 5/5 |
| 2 | `02_determinant_02.md` | Determinant of an integer matrix | matrix size n = 6 | 18208 | 0.09 | 5/5 |
| 3 | `03_determinant_03.md` | Determinant of an integer matrix | matrix size n = 6 | 18563 | 0.12 | 5/5 |
| 4 | `04_determinant_04.md` | Determinant of an integer matrix | matrix size n = 6 | 18824 | 0.07 | 5/5 |
| 5 | `05_determinant_05.md` | Determinant of an integer matrix | matrix size n = 6 | 16638 | 0.13 | 5/5 |
| 6 | `06_determinant_06.md` | Determinant of an integer matrix | matrix size n = 6 | 16263 | 0.13 | 5/5 |
| 7 | `07_determinant_07.md` | Determinant of an integer matrix | matrix size n = 6 | 16252 | 0.23 | 8/8 |
| 8 | `08_determinant_08.md` | Determinant of an integer matrix | matrix size n = 6 | 16244 | 0.16 | 5/5 |
| 9 | `09_determinant_09.md` | Determinant of an integer matrix | matrix size n = 6 | 15781 | 0.19 | 5/5 |
| 10 | `10_determinant_10.md` | Determinant of an integer matrix | matrix size n = 6 | 20552 | 0.17 | 4/5 |

⚠ — accepted as near-threshold (CV slightly above 0.25), see REPORT_ladder.md.
