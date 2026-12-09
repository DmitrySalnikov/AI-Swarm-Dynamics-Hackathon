# Benchmark Task Catalog

Complete reference of all benchmark tasks used in the paper ([AndreySeryakov/semantic-detection-paper](https://github.com/AndreySeryakov/semantic-detection-paper)) and supporting experiments in this repository.

## Contents

1. [Paper Main Sets — Ladder `set_v3`](#1-paper-main-sets--ladder-set_v3) (40 tasks)
2. [Ladder `set_v2` (including Paper Prelude Tasks)](#2-ladder-set_v2-including-paper-prelude-tasks) (40 tasks)
3. [Ladder `v1` (Initial Semantic-Similarity Ladder)](#3-ladder-v1-initial-semantic-similarity-ladder) (40 tasks)
4. [Original Hackathon Sets (`set_3` and `set_4`)](#4-original-hackathon-sets-set_3-and-set_4) (20 tasks)

Total: **140 tasks** across 14 JSONL files.

## 1. Paper Main Sets — Ladder `set_v3`

Primary benchmark sets used in `semantic-detection-paper` (`DeepSeek-V4.1-Flash`, 12–26k tokens, CV <= 0.25, >= 4/5 correct). In the manuscript: **Rung 1** = *Distinct fields*, **Rung 3** = *Single field* (linear algebra), **Rung 4** = *Single template* (determinants; note `set_v3/rung_4.jsonl` uses 7x7 determinants while `set_v2/rung_4.jsonl` uses 6x6 determinants). **Rung 2** (physics sections) is included for completeness.

### Rung 1 — Distinct fields (`bench/ladder/set_v3/rung_1.jsonl`)

| # | ID | Domain | Title | Source | Check | Reference Answer |
|---:|---|---|---|---|---|---|
| 1 | `ladder_v3_rung_1/accounting` | `accounting` | Cost of goods sold: FIFO, LIFO, moving average | own generator (answer computed by code) | `list (rel_tol=2e-05)` | `9377.05,9381.09,9379.61` |
| 2 | `ladder_v3_rung_1/astronomy` | `astronomy` | Stellar magnitudes, parallax, Kepler's third law | own generator (answer computed by code) | `list (rel_tol=0.002)` | `154.578,78.0137,39.2019,77.983,-3.52887,117.747,74.8073,0...` |
| 3 | `ladder_v3_rung_1/demography` | `demography` | Life table: life expectancy | own generator (answer computed by code) | `list (rel_tol=0.002)` | `22.5868,7.26804` |
| 4 | `ladder_v3_rung_1/epidemiology` | `epidemiology` | Discrete SIR model | own generator (answer computed by code) | `list (rel_tol=0.002)` | `39113.6,588.111,255.276` |
| 5 | `ladder_v3_rung_1/geometry` | `geometry` | Area of a polygon with integer vertices | own generator (answer computed by code) | `num (rel_tol=0)` | `17495.5` |
| 6 | `ladder_v3_rung_1/logic` | `logic` | Zebra (Einstein) logic puzzle | Reasoning Gym zebra_puzzles (reasoning-gym 0.1.19; question changed to the Name row) (generated; generator seed in task data) | `list` | `alice,eric,arnold,carol,emily,bob,david` |
| 7 | `ladder_v3_rung_1/number_theory` | `number_theory` | Multiplicative order modulo m | own generator (answer computed by code) | `list (rel_tol=0)` | `5,22,7,156,48,22,26,16,8,80,34,96,4,26,46,9,82,3,21,6,10,...` |
| 8 | `ladder_v3_rung_1/pharmacology` | `pharmacology` | Drug concentration after repeated doses | own generator (answer computed by code) | `list (rel_tol=0.002)` | `9.94796,6.38714,7.84238,11.7793,11.0603,43.5746` |
| 9 | `ladder_v3_rung_1/probability` | `probability` | Absorbing Markov chain | own generator (answer computed by code) | `list (rel_tol=0.002)` | `0.563422,3.21891` |
| 10 | `ladder_v3_rung_1/statistics` | `statistics` | Least-squares regression | own generator (answer computed by code) | `list (rel_tol=0)` | `-1809477/957658,-18976433/957658` |

<details>
<summary>Full problem statements (10 tasks)</summary>

#### 1. `ladder_v3_rung_1/accounting` — Cost of goods sold: FIFO, LIFO, moving average

**Domain:** `accounting` · **Source:** own generator (answer computed by code) · **Generator:** `r1_inventory` (`number of transactions K=32`, seed `100`) · **Selection:** mean 18508 tok, CV 0.202, correct 5/5

```text
A shop starts the month with 95 units of a product carried at $6.12 per unit. During the month it has the following 32 transactions, in this order:
1. purchase of 92 units at $7.47 per unit
2. sale of 13 units
3. sale of 56 units
4. sale of 116 units
5. purchase of 27 units at $8.14 per unit
6. purchase of 91 units at $5.12 per unit
7. purchase of 83 units at $5.37 per unit
8. purchase of 142 units at $7.42 per unit
9. sale of 192 units
10. purchase of 138 units at $4.83 per unit
11. sale of 10 units
12. sale of 156 units
13. purchase of 102 units at $6.09 per unit
14. purchase of 43 units at $5.77 per unit
15. sale of 115 units
16. purchase of 81 units at $5.30 per unit
17. sale of 8 units
18. purchase of 29 units at $5.83 per unit
19. purchase of 121 units at $6.52 per unit
20. sale of 188 units
21. purchase of 146 units at $7.91 per unit
22. sale of 208 units
23. sale of 5 units
24. purchase of 39 units at $5.21 per unit
25. purchase of 91 units at $5.67 per unit
26. sale of 48 units
27. sale of 155 units
28. purchase of 54 units at $7.44 per unit
29. sale of 9 units
30. sale of 87 units
31. purchase of 120 units at $8.14 per unit
32. sale of 97 units

Using a perpetual inventory system, find the cost of goods sold for the month under (1) FIFO, (2) LIFO and (3) the moving weighted-average method (recompute the average cost after each purchase; do not round intermediate results). Give the 3 amounts in dollars, rounded to the cent, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `9377.05,9381.09,9379.61` (`list (rel_tol=2e-05)`)

#### 2. `ladder_v3_rung_1/astronomy` — Stellar magnitudes, parallax, Kepler's third law

**Domain:** `astronomy` · **Source:** own generator (answer computed by code) · **Generator:** `r1_astro` (`number of cases K=35`, seed `100`) · **Selection:** mean 17926 tok, CV 0.189, correct 5/5

```text
Astronomy. Use: 1 pc = 3.2616 light years; distance in pc = 1 / (parallax in arcseconds); absolute magnitude M = m − 5·log10(d / 10 pc); a difference of 5 magnitudes is a factor of exactly 100 in luminosity; Kepler's third law in the form T² = a³ / M (T in years, a in AU, M in solar masses, planet mass negligible). Find the requested quantity in each of the following 35 independent situations:
1. a star has a parallax of 21.1 milliarcseconds; its distance in light years.
2. a planet orbits a star of 2.32 solar masses on an orbit with semi-major axis 24.17 AU; its orbital period in years.
3. a star has a parallax of 83.2 milliarcseconds; its distance in light years.
4. star X has absolute magnitude 9.86 and star Y has absolute magnitude 14.59; the ratio of the luminosity of X to that of Y.
5. a star of apparent magnitude 9.47 is at a distance of 3979 pc; its absolute magnitude.
6. a star has a parallax of 27.7 milliarcseconds; its distance in light years.
7. a star has a parallax of 43.6 milliarcseconds; its distance in light years.
8. star X has absolute magnitude -4.69 and star Y has absolute magnitude -5.72; the ratio of the luminosity of X to that of Y.
9. a star has a parallax of 78.6 milliarcseconds; its distance in light years.
10. star X has absolute magnitude 5.3 and star Y has absolute magnitude -1.3; the ratio of the luminosity of X to that of Y.
11. a star of apparent magnitude 3.35 is at a distance of 2919 pc; its absolute magnitude.
12. star X has absolute magnitude -2.13 and star Y has absolute magnitude -7.24; the ratio of the luminosity of X to that of Y.
13. a star has a parallax of 46.4 milliarcseconds; its distance in light years.
14. star X has absolute magnitude -4.27 and star Y has absolute magnitude -5.05; the ratio of the luminosity of X to that of Y.
15. a star of apparent magnitude 10.17 is at a distance of 4707 pc; its absolute magnitude.
16. a star of apparent magnitude 4.52 is at a distance of 2243 pc; its absolute magnitude.
17. a planet orbits a star of 2.61 solar masses on an orbit with semi-major axis 34.62 AU; its orbital period in years.
18. star X has absolute magnitude 6.18 and star Y has absolute magnitude 8.37; the ratio of the luminosity of X to that of Y.
19. a star has a parallax of 56.3 milliarcseconds; its distance in light years.
20. a star of apparent magnitude 3.04 is at a distance of 3448 pc; its absolute magnitude.
21. a planet orbits a star of 0.89 solar masses on an orbit with semi-major axis 6.88 AU; its orbital period in years.
22. a star of apparent magnitude 13.33 is at a distance of 3240 pc; its absolute magnitude.
23. a planet orbits a star of 2.72 solar masses on an orbit with semi-major axis 2.2 AU; its orbital period in years.
24. star X has absolute magnitude 1.97 and star Y has absolute magnitude -4.54; the ratio of the luminosity of X to that of Y.
25. a planet orbits a star of 1.71 solar masses on an orbit with semi-major axis 26.92 AU; its orbital period in years.
26. star X has absolute magnitude 10.22 and star Y has absolute magnitude 6.89; the ratio of the luminosity of X to that of Y.
27. a star of apparent magnitude 8.52 is at a distance of 4914 pc; its absolute magnitude.
28. star X has absolute magnitude 8.96 and star Y has absolute magnitude 2.29; the ratio of the luminosity of X to that of Y.
29. a star of apparent magnitude 14.79 is at a distance of 920 pc; its absolute magnitude.
30. star X has absolute magnitude -1.94 and star Y has absolute magnitude -4.38; the ratio of the luminosity of X to that of Y.
31. a planet orbits a star of 1.85 solar masses on an orbit with semi-major axis 39.56 AU; its orbital period in years.
32. star X has absolute magnitude 10.09 and star Y has absolute magnitude 8.75; the ratio of the luminosity of X to that of Y.
33. star X has absolute magnitude 0.43 and star Y has absolute magnitude -4.52; the ratio of the luminosity of X to that of Y.
34. a star has a parallax of 15.4 milliarcseconds; its distance in light years.
35. a star has a parallax of 85.4 milliarcseconds; its distance in light years.

Give the 35 requested values, each with 4 significant figures, in the order listed, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `154.578,78.0137,39.2019,77.983,-3.52887,117.747,74.8073,0.387258,41.4962,0.00229087,-8.97617,0.00903649,70.2931,0.487528,-3.19372,-7.23415,126.087,7.51623,57.9325,-9.64784,19.1288,0.777275,1.97856,0.00248886,106.811,0.0465586,-4.93718,0.00214783,4.97106,0.105682,182.936,0.291072,0.0104713,211.792,38.192` (`list (rel_tol=0.002)`)

#### 3. `ladder_v3_rung_1/demography` — Life table: life expectancy

**Domain:** `demography` · **Source:** own generator (answer computed by code) · **Generator:** `r1_life_table` (`number of ages n=65`, seed `100`) · **Selection:** mean 16594 tok, CV 0.132, correct 5/5

```text
A cohort life table starts with 100000 newborns. The probability of dying within the year of age x (between exact ages x and x + 1) is q_x:
age 0: q = 0.0092
age 1: q = 0.0124
age 2: q = 0.0075
age 3: q = 0.0162
age 4: q = 0.0152
age 5: q = 0.0123
age 6: q = 0.013
age 7: q = 0.0308
age 8: q = 0.0228
age 9: q = 0.0367
age 10: q = 0.0095
age 11: q = 0.0429
age 12: q = 0.0395
age 13: q = 0.0223
age 14: q = 0.0432
age 15: q = 0.0079
age 16: q = 0.0215
age 17: q = 0.0676
age 18: q = 0.0578
age 19: q = 0.0228
age 20: q = 0.0894
age 21: q = 0.075
age 22: q = 0.1089
age 23: q = 0.0351
age 24: q = 0.0785
age 25: q = 0.0456
age 26: q = 0.1261
age 27: q = 0.0159
age 28: q = 0.1548
age 29: q = 0.1074
age 30: q = 0.0923
age 31: q = 0.0593
age 32: q = 0.03
age 33: q = 0.2011
age 34: q = 0.1589
age 35: q = 0.0669
age 36: q = 0.0792
age 37: q = 0.2027
age 38: q = 0.0808
age 39: q = 0.2421
age 40: q = 0.124
age 41: q = 0.1333
age 42: q = 0.1116
age 43: q = 0.0346
age 44: q = 0.0335
age 45: q = 0.3128
age 46: q = 0.1027
age 47: q = 0.1221
age 48: q = 0.0559
age 49: q = 0.0442
age 50: q = 0.2727
age 51: q = 0.0518
age 52: q = 0.1488
age 53: q = 0.0998
age 54: q = 0.356
age 55: q = 0.2178
age 56: q = 0.234
age 57: q = 0.4614
age 58: q = 0.2316
age 59: q = 0.2205
age 60: q = 0.2109
age 61: q = 0.1733
age 62: q = 0.1462
age 63: q = 0.2904
age 64: q = 0.2661
age 65: q = 1 (everyone alive at age 65 dies within that year).
Assume deaths are spread uniformly within each year of age, so a person dying in a year lives half of it on average. Find (1) the life expectancy at birth e_0 and (2) the life expectancy at exact age 32, in years. Give the 2 values, each with 4 significant figures, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `22.5868,7.26804` (`list (rel_tol=0.002)`)

#### 4. `ladder_v3_rung_1/epidemiology` — Discrete SIR model

**Domain:** `epidemiology` · **Source:** own generator (answer computed by code) · **Generator:** `r1_sir` (`number of days T=20`, seed `100`) · **Selection:** mean 23061 tok, CV 0.215, correct 5/5

```text
A discrete-time SIR epidemic model: a closed population of N = 39957 people; on day 0 there are 22 infected people and everyone else is susceptible. Each day the numbers are updated simultaneously from the previous day's values:
  new infections = β·S·I/N with β = 0.26,
  new recoveries = γ·I with γ = 0.08,
  S ← S − new infections, I ← I + new infections − new recoveries, R ← R + new recoveries.
Numbers are not rounded to whole people. Find S, I and R after 20 days. Give the 3 values, each with 4 significant figures, in this order, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `39113.6,588.111,255.276` (`list (rel_tol=0.002)`)

#### 5. `ladder_v3_rung_1/geometry` — Area of a polygon with integer vertices

**Domain:** `geometry` · **Source:** own generator (answer computed by code) · **Generator:** `r1_geom_polygon` (`number of vertices=200`, seed `100`) · **Selection:** mean 15875 tok, CV 0.079, correct 5/5

```text
A simple (non-self-intersecting) polygon has 200 vertices with integer coordinates, listed in counter-clockwise order (P200 is joined back to P1):
  P1: (83, 94)
  P2: (82, 99)
  P3: (67, 78)
  P4: (60, 69)
  P5: (73, 104)
  P6: (72, 106)
  P7: (45, 48)
  P8: (45, 52)
  P9: (45, 59)
  P10: (43, 56)
  P11: (47, 83)
  P12: (40, 58)
  P13: (42, 77)
  P14: (42, 92)
  P15: (39, 88)
  P16: (34, 56)
  P17: (35, 102)
  P18: (31, 91)
  P19: (28, 73)
  P20: (24, 115)
  P21: (23, 94)
  P22: (25, 48)
  P23: (15, 114)
  P24: (18, 79)
  P25: (11, 100)
  P26: (20, 50)
  P27: (8, 89)
  P28: (3, 97)
  P29: (11, 65)
  P30: (15, 46)
  P31: (-11, 106)
  P32: (-4, 84)
  P33: (-19, 106)
  P34: (-9, 82)
  P35: (-22, 97)
  P36: (-7, 70)
  P37: (-2, 56)
  P38: (5, 43)
  P39: (-9, 59)
  P40: (-7, 54)
  P41: (-35, 83)
  P42: (-27, 71)
  P43: (-41, 82)
  P44: (-29, 66)
  P45: (-40, 71)
  P46: (-29, 58)
  P47: (-41, 64)
  P48: (-16, 42)
  P49: (-23, 46)
  P50: (-39, 54)
  P51: (-48, 56)
  P52: (-13, 32)
  P53: (-15, 32)
  P54: (-46, 45)
  P55: (-48, 43)
  P56: (-70, 50)
  P57: (-48, 37)
  P58: (-26, 27)
  P59: (-71, 40)
  P60: (-12, 19)
  P61: (-68, 32)
  P62: (-76, 29)
  P63: (-20, 17)
  P64: (-73, 23)
  P65: (-67, 20)
  P66: (-41, 13)
  P67: (-46, 12)
  P68: (-56, 10)
  P69: (-18, 7)
  P70: (-18, 6)
  P71: (-68, 0)
  P72: (-51, 0)
  P73: (-26, 0)
  P74: (-27, -2)
  P75: (-35, -5)
  P76: (-16, -3)
  P77: (-37, -10)
  P78: (-41, -14)
  P79: (-58, -23)
  P80: (-67, -29)
  P81: (-52, -26)
  P82: (-28, -18)
  P83: (-37, -24)
  P84: (-40, -29)
  P85: (-4, -12)
  P86: (-34, -32)
  P87: (-30, -32)
  P88: (-19, -27)
  P89: (-47, -50)
  P90: (-44, -51)
  P91: (-1, -19)
  P92: (-46, -60)
  P93: (-41, -60)
  P94: (-24, -46)
  P95: (-6, -31)
  P96: (-19, -50)
  P97: (-20, -55)
  P98: (-33, -76)
  P99: (-8, -47)
  P100: (-16, -62)
  P101: (-14, -64)
  P102: (-12, -67)
  P103: (-4, -58)
  P104: (-7, -71)
  P105: (9, -38)
  P106: (-8, -82)
  P107: (13, -37)
  P108: (17, -30)
  P109: (11, -53)
  P110: (1, -95)
  P111: (10, -75)
  P112: (8, -95)
  P113: (19, -53)
  P114: (20, -64)
  P115: (22, -61)
  P116: (23, -78)
  P117: (27, -80)
  P118: (28, -84)
  P119: (31, -68)
  P120: (33, -80)
  P121: (37, -83)
  P122: (37, -55)
  P123: (36, -32)
  P124: (48, -89)
  P125: (44, -62)
  P126: (40, -32)
  P127: (44, -41)
  P128: (45, -39)
  P129: (61, -80)
  P130: (54, -54)
  P131: (67, -79)
  P132: (74, -86)
  P133: (51, -36)
  P134: (51, -31)
  P135: (69, -60)
  P136: (56, -35)
  P137: (57, -33)
  P138: (88, -75)
  P139: (57, -29)
  P140: (90, -66)
  P141: (80, -51)
  P142: (101, -69)
  P143: (86, -49)
  P144: (97, -57)
  P145: (99, -54)
  P146: (77, -31)
  P147: (97, -47)
  P148: (77, -28)
  P149: (92, -35)
  P150: (83, -27)
  P151: (108, -39)
  P152: (67, -13)
  P153: (88, -23)
  P154: (107, -30)
  P155: (118, -31)
  P156: (115, -27)
  P157: (90, -15)
  P158: (82, -9)
  P159: (95, -12)
  P160: (98, -11)
  P161: (88, -6)
  P162: (137, -14)
  P163: (86, -2)
  P164: (106, -4)
  P165: (114, -1)
  P166: (82, 4)
  P167: (82, 5)
  P168: (77, 7)
  P169: (130, 10)
  P170: (89, 10)
  P171: (90, 12)
  P172: (103, 16)
  P173: (77, 14)
  P174: (105, 22)
  P175: (112, 26)
  P176: (112, 28)
  P177: (93, 26)
  P178: (130, 39)
  P179: (99, 32)
  P180: (100, 35)
  P181: (120, 45)
  P182: (87, 33)
  P183: (71, 28)
  P184: (93, 42)
  P185: (122, 59)
  P186: (81, 39)
  P187: (99, 53)
  P188: (81, 44)
  P189: (116, 72)
  P190: (80, 47)
  P191: (79, 49)
  P192: (62, 38)
  P193: (105, 82)
  P194: (65, 44)
  P195: (83, 65)
  P196: (57, 40)
  P197: (75, 63)
  P198: (56, 43)
  P199: (81, 80)
  P200: (89, 97)

Find the area of the polygon. The exact area is an integer or a half-integer; give it exactly (e.g. 1234 or 1234.5).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `17495.5` (`num (rel_tol=0)`)

#### 6. `ladder_v3_rung_1/logic` — Zebra (Einstein) logic puzzle

**Domain:** `logic` · **Source:** Reasoning Gym zebra_puzzles (reasoning-gym 0.1.19; question changed to the Name row) (generated; generator seed in task data) · **Generator:** `r1d_zebra` (`number of houses = number of characteristics p=7`, seed `100`) · **Selection:** mean 14877 tok, CV 0.221, correct 5/5

```text
This is a logic puzzle. There are 7 houses (numbered 1 on the left, 7 on the right), from the perspective of someone standing across the street from them. Each has a different person in them. They have different characteristics:
 - Each person has a unique name: alice, eric, arnold, carol, bob, david, emily
 - The people keep different animals: bird, rabbit, fish, horse, pig, cat, dog
 - Each person has a favorite drink: milk, root beer, tea, coffee, boba tea, water, wine
 - The people are of nationalities: mexican, brit, chinese, german, norwegian, dane, swede
 - Each mother is accompanied by their child: meredith, alice, timothy, billy, samantha, bella, fred
 - People use different phone models: sony xperia 5, iphone 13, oneplus 9, huawei p50, google pixel 6, samsung galaxy s21, xiaomi mi 11
 - Everyone has a different favorite cigar: blends, dunhill, pall mall, prince, blue master, red eye, yellow monster

1. The person's child is named Meredith is the person who keeps horses.
2. The person who uses an iPhone 13 is the Prince smoker.
3. The person who smokes many different blends is the person who uses a Samsung Galaxy S21.
4. Eric is the person who smokes Blue Master.
5. The tea drinker is the person who uses a Xiaomi Mi 11.
6. Emily is the coffee drinker.
7. The British person is directly left of the person who uses a Huawei P50.
8. The dog owner is the person who likes milk.
9. Carol is the British person.
10. The person who smokes Yellow Monster is the pig owner.
11. The person's child is named Bella and David are next to each other.
12. The person who uses a OnePlus 9 is the person who smokes Blue Master.
13. The cat lover is the Swedish person.
14. Alice and the Norwegian are next to each other.
15. The rabbit owner is the person who uses an iPhone 13.
16. The person's child is named Samantha is the fish enthusiast.
17. The person who uses a Google Pixel 6 is in the sixth house.
18. The person who is the mother of Timothy is the German.
19. The coffee drinker is in the fifth house.
20. The person who uses a Sony Xperia 5 and the person's child is named Meredith are next to each other.
21. The Dane is the person who smokes Red Eye.
22. The cat lover is the one who only drinks water.
23. The rabbit owner is the root beer lover.
24. The Swedish person and David are next to each other.
25. The fish enthusiast is the person who uses a Huawei P50.
26. The wine drinker is in the second house.
27. The person's child is named Fred is the Chinese.
28. The person who is the mother of Billy is directly left of the dog owner.
29. The pig owner is David.
30. Arnold and the British person are next to each other.
31. The person's child is named Meredith is the wine drinker.
32. The Dunhill smoker is the German.

Who lives in each house? Give the final answer as a comma-separated list of the 7 names (as spelled in the list of names) of the people in houses 1, 2, ..., 7 in this order.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `alice,eric,arnold,carol,emily,bob,david` (`list`)

#### 7. `ladder_v3_rung_1/number_theory` — Multiplicative order modulo m

**Domain:** `number_theory` · **Source:** own generator (answer computed by code) · **Generator:** `r1_nt_order` (`number of (a, m) pairs=30`, seed `100`) · **Selection:** mean 12214 tok, CV 0.097, correct 5/5

```text
The multiplicative order of a modulo m (for gcd(a, m) = 1) is the smallest positive integer k such that a^k ≡ 1 (mod m). Find the multiplicative order for each of the following pairs:
1. a = 21, m = 100
2. a = 21, m = 46
3. a = 35, m = 86
4. a = 72, m = 157
5. a = 95, m = 97
6. a = 45, m = 67
7. a = 11, m = 212
8. a = 57, m = 170
9. a = 87, m = 170
10. a = 160, m = 187
11. a = 77, m = 137
12. a = 15, m = 97
13. a = 4, m = 17
14. a = 163, m = 212
15. a = 11, m = 94
16. a = 32, m = 73
17. a = 79, m = 166
18. a = 144, m = 157
19. a = 25, m = 196
20. a = 113, m = 171
21. a = 101, m = 187
22. a = 37, m = 55
23. a = 3, m = 58
24. a = 7, m = 15
25. a = 12, m = 101
26. a = 15, m = 119
27. a = 67, m = 77
28. a = 71, m = 115
29. a = 59, m = 90
30. a = 144, m = 167

Give the 30 orders as integers, separated by commas, in the order given.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `5,22,7,156,48,22,26,16,8,80,34,96,4,26,46,9,82,3,21,6,10,20,28,4,100,8,3,11,6,83` (`list (rel_tol=0)`)

#### 8. `ladder_v3_rung_1/pharmacology` — Drug concentration after repeated doses

**Domain:** `pharmacology` · **Source:** own generator (answer computed by code) · **Generator:** `r1_pk_doses` (`number of cases K=6`, seed `100`) · **Selection:** mean 20173 tok, CV 0.126, correct 5/5

```text
Pharmacokinetics, one-compartment model with instantaneous intravenous bolus doses and first-order elimination (each dose instantly raises the concentration by dose / volume; concentrations from separate doses add up). In each of the following 6 independent regimens find the requested concentration:
1. a dose of 600 mg every 12 h, 5 doses in total starting at t = 0; volume of distribution 65 L, elimination half-life 14.8 h; plasma concentration in mg/L at t = 63.1 h.
2. a dose of 90 mg every 4 h, 2 doses in total starting at t = 0; volume of distribution 10 L, elimination half-life 21.7 h; plasma concentration in mg/L at t = 34.5 h.
3. a dose of 350 mg every 6 h, 3 doses in total starting at t = 0; volume of distribution 77 L, elimination half-life 24.0 h; plasma concentration in mg/L at t = 25.5 h.
4. a dose of 320 mg every 8 h, 6 doses in total starting at t = 0; volume of distribution 32 L, elimination half-life 11.0 h; plasma concentration in mg/L at t = 12.9 h.
5. a dose of 950 mg every 6 h, 8 doses in total starting at t = 0; volume of distribution 79 L, elimination half-life 23.2 h; plasma concentration in mg/L at t = 2.8 h.
6. a dose of 760 mg every 24 h, 6 doses in total starting at t = 0; volume of distribution 16 L, elimination half-life 18.8 h; plasma concentration in mg/L at t = 62.8 h.

Give the 6 requested values, each with 4 significant figures, in the order listed, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `9.94796,6.38714,7.84238,11.7793,11.0603,43.5746` (`list (rel_tol=0.002)`)

#### 9. `ladder_v3_rung_1/probability` — Absorbing Markov chain

**Domain:** `probability` · **Source:** own generator (answer computed by code) · **Generator:** `r1_markov` (`number of transient states n=12`, seed `100`) · **Selection:** mean 12939 tok, CV 0.191, correct 5/5

```text
A token moves on the states S1, …, S12, W and L. Each step it moves from its current state according to the transition probabilities below (a move to the same state is allowed); W and L are absorbing (the token stays there forever).
from S1: to S3 with probability 0.3, to S5 with probability 0.3, to S12 with probability 0.2, to L with probability 0.2
from S2: to S2 with probability 0.3, to S9 with probability 0.3, to L with probability 0.4
from S3: to S1 with probability 0.3, to S3 with probability 0.2, to S4 with probability 0.1, to W with probability 0.4
from S4: to S3 with probability 0.3, to S7 with probability 0.2, to W with probability 0.5
from S5: to S5 with probability 0.4, to S12 with probability 0.3, to L with probability 0.3
from S6: to S7 with probability 0.3, to L with probability 0.7
from S7: to S11 with probability 0.1, to S12 with probability 0.3, to W with probability 0.3, to L with probability 0.3
from S8: to S4 with probability 0.3, to S9 with probability 0.6, to W with probability 0.1
from S9: to S6 with probability 0.5, to S11 with probability 0.5
from S10: to S9 with probability 0.3, to W with probability 0.4, to L with probability 0.3
from S11: to S8 with probability 0.4, to S10 with probability 0.3, to L with probability 0.3
from S12: to S4 with probability 0.7, to W with probability 0.3

The token starts in S1. Find (1) the probability that it is eventually absorbed in W and (2) the expected number of steps until it is absorbed (in W or L). Give the 2 values, each with 4 significant figures, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `0.563422,3.21891` (`list (rel_tol=0.002)`)

#### 10. `ladder_v3_rung_1/statistics` — Least-squares regression

**Domain:** `statistics` · **Source:** own generator (answer computed by code) · **Generator:** `r1_stat_ols` (`number of data points=180`, seed `100`) · **Selection:** mean 16554 tok, CV 0.118, correct 5/5

```text
Fit the straight line y = a + b·x to the following 180 data points (x, y) by ordinary least squares, i.e. choose a and b to minimise Σ (y_i − a − b·x_i)²:
  (19, -65)
  (3, -22)
  (23, -58)
  (9, -28)
  (19, -41)
  (11, -39)
  (20, -51)
  (3, -26)
  (9, -22)
  (1, -22)
  (11, -28)
  (19, -68)
  (25, -55)
  (1, -30)
  (17, -43)
  (22, -66)
  (25, -61)
  (8, -48)
  (23, -70)
  (16, -58)
  (16, -49)
  (7, -39)
  (21, -56)
  (1, -16)
  (0, -24)
  (24, -59)
  (0, -12)
  (6, -38)
  (10, -33)
  (10, -29)
  (21, -76)
  (14, -36)
  (22, -71)
  (9, -46)
  (3, -22)
  (12, -46)
  (21, -55)
  (1, -17)
  (8, -32)
  (8, -32)
  (18, -53)
  (3, -31)
  (21, -53)
  (10, -49)
  (25, -63)
  (10, -44)
  (7, -19)
  (9, -36)
  (21, -59)
  (9, -31)
  (0, -14)
  (20, -52)
  (15, -43)
  (16, -47)
  (6, -29)
  (17, -47)
  (21, -52)
  (22, -72)
  (20, -51)
  (23, -60)
  (4, -18)
  (18, -56)
  (0, -19)
  (4, -23)
  (15, -47)
  (22, -74)
  (10, -49)
  (0, -22)
  (21, -65)
  (7, -28)
  (10, -38)
  (15, -43)
  (7, -28)
  (14, -57)
  (20, -43)
  (21, -63)
  (14, -47)
  (23, -80)
  (11, -37)
  (15, -56)
  (0, -20)
  (15, -48)
  (10, -46)
  (16, -55)
  (8, -25)
  (15, -48)
  (11, -45)
  (16, -55)
  (11, -36)
  (12, -49)
  (0, -16)
  (25, -55)
  (24, -60)
  (17, -67)
  (20, -51)
  (21, -62)
  (13, -46)
  (3, -34)
  (7, -35)
  (5, -34)
  (25, -66)
  (6, -31)
  (5, -39)
  (0, -23)
  (22, -59)
  (25, -66)
  (18, -62)
  (25, -71)
  (11, -44)
  (1, -25)
  (8, -39)
  (8, -35)
  (12, -38)
  (10, -32)
  (1, -22)
  (23, -72)
  (23, -59)
  (13, -45)
  (21, -66)
  (8, -30)
  (14, -42)
  (12, -30)
  (13, -40)
  (22, -77)
  (19, -59)
  (24, -51)
  (13, -37)
  (21, -60)
  (0, -13)
  (23, -58)
  (11, -52)
  (4, -23)
  (20, -50)
  (20, -54)
  (24, -66)
  (5, -24)
  (24, -62)
  (3, -19)
  (5, -16)
  (15, -51)
  (18, -48)
  (4, -37)
  (18, -55)
  (4, -29)
  (11, -39)
  (5, -30)
  (20, -53)
  (7, -29)
  (5, -24)
  (1, -23)
  (1, -15)
  (3, -23)
  (14, -51)
  (11, -42)
  (8, -49)
  (21, -60)
  (2, -32)
  (3, -27)
  (16, -54)
  (9, -40)
  (14, -54)
  (1, -32)
  (3, -26)
  (4, -36)
  (8, -34)
  (21, -67)
  (15, -35)
  (19, -57)
  (4, -35)
  (17, -49)
  (8, -19)
  (24, -79)
  (4, -41)
  (23, -72)
  (14, -47)
  (14, -51)
  (1, -26)
  (3, -31)
  (9, -41)
  (7, -29)

Give the slope b and the intercept a exactly, as reduced fractions p/q (or integers), separated by a comma, in the order: b, a.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-1809477/957658,-18976433/957658` (`list (rel_tol=0)`)

</details>

### Rung 2 — Physics sections (`bench/ladder/set_v3/rung_2.jsonl`)

| # | ID | Domain | Title | Source | Check | Reference Answer |
|---:|---|---|---|---|---|---|
| 1 | `ladder_v3_rung_2/ac_circuits` | `ac_circuits` | Series RLC AC circuit | own generator (answer computed by code) | `list (rel_tol=0.002)` | `52.2224,160.051,0.832724,83.6226,7.58221,37.5896,3.83835,...` |
| 2 | `ladder_v3_rung_2/capacitors` | `capacitors` | Charge sharing between capacitors | own generator (answer computed by code) | `list (rel_tol=0.002)` | `0.0159073,238.731,3.29008,1854.22,1608.36,126.847,70.5541...` |
| 3 | `ladder_v3_rung_2/em_induction` | `em_induction` | Electromagnetic induction | own generator (answer computed by code) | `list (rel_tol=0.002)` | `0.978007,500.469,334.399,30.3137,0.00338786,0.29997,1504....` |
| 4 | `ladder_v3_rung_2/gravitation` | `gravitation` | Satellite orbits | own generator (answer computed by code) | `list (rel_tol=0.002)` | `731.759,1045.35,1.11637,22.1252,3.32395,116.247,162.115,1...` |
| 5 | `ladder_v3_rung_2/hydrostatics` | `hydrostatics` | Buoyancy and Archimedes' principle | own generator (answer computed by code) | `list (rel_tol=0.002)` | `17.9167,8.10536,11.6949,150.197,41.5759,2.24,2.90294,32.7...` |
| 6 | `ladder_v3_rung_2/kinetic_theory` | `kinetic_theory` | Kinetic theory of gases | own generator (answer computed by code) | `list (rel_tol=0.002)` | `770.048,219.514,729.052,12.6027,23.5046,3.8674,290.46,88....` |
| 7 | `ladder_v3_rung_2/oscillations` | `oscillations` | Damped and driven oscillations | own generator (answer computed by code) | `list (rel_tol=0.002)` | `-0.0237178,0.108626,-0.00625598,0.17028,-0.0437061,0.0609...` |
| 8 | `ladder_v3_rung_2/photoelectric` | `photoelectric` | Photoelectric effect | own generator (answer computed by code) | `list (rel_tol=0.002)` | `869.363,525.422,0.557455,1.32599,0.715419,266.666,2.66761...` |
| 9 | `ladder_v3_rung_2/polarisation` | `polarisation` | Chain of polarisers | own generator (answer computed by code) | `list (rel_tol=0.002)` | `43.6652,38.6887,31.704,22.4451,18.8629,17.4125,14.2229,9....` |
| 10 | `ladder_v3_rung_2/projectile_motion` | `projectile_motion` | Projectile motion | own generator (answer computed by code) | `list (rel_tol=0.002)` | `282.612,87.2429,114.975,55.0345,107.974,40.4649,49.4209,3...` |

<details>
<summary>Full problem statements (10 tasks)</summary>

#### 1. `ladder_v3_rung_2/ac_circuits` — Series RLC AC circuit

**Domain:** `ac_circuits` · **Source:** own generator (answer computed by code) · **Generator:** `r2_ac_rlc` (`number of cases K=15`, seed `100`) · **Selection:** mean 23933 tok, CV 0.116, correct 4/5

```text
AC circuits (ideal components, steady state). In each of the following 15 independent situations find the requested quantity:
1. a series circuit of a 58 Ω resistor, a 333 mH inductor and a 103 µF capacitor is driven by a sinusoidal source of 89 V rms at 50 Hz; average power in W.
2. a series circuit of a 95 Ω resistor, a 370 mH inductor and a 36 µF capacitor is driven by a sinusoidal source of 150 V rms at 60 Hz; average power in W.
3. a series circuit of a 28 Ω resistor, a 684 mH inductor and a 122 µF capacitor is driven by a sinusoidal source of 198 V rms at 60 Hz; rms current in A.
4. a series circuit of a 232 Ω resistor, a 866 mH inductor and a 153 µF capacitor is driven by a sinusoidal source of 99 V rms at 60 Hz; rms voltage across the inductor in V.
5. a series circuit of a 23 Ω resistor, a 138 mH inductor and a 79 µF capacitor is driven by a sinusoidal source of 160 V rms at 50 Hz; phase angle in degrees by which the source voltage leads the current (negative if it lags).
6. a series circuit of a 188 Ω resistor, a 524 mH inductor and a 160 µF capacitor is driven by a sinusoidal source of 228 V rms at 50 Hz; phase angle in degrees by which the source voltage leads the current (negative if it lags).
7. a series circuit of a 284 Ω resistor, a 39 mH inductor and a 153 µF capacitor is driven by a sinusoidal source of 36 V rms at 512 Hz; average power in W.
8. a series circuit of a 258 Ω resistor, a 213 mH inductor and a 21 µF capacitor is driven by a sinusoidal source of 141 V rms at 50 Hz; phase angle in degrees by which the source voltage leads the current (negative if it lags).
9. a series circuit of a 113 Ω resistor, a 402 mH inductor and a 56 µF capacitor is driven by a sinusoidal source of 198 V rms at 255 Hz; average power in W.
10. a series circuit of a 225 Ω resistor, a 674 mH inductor and a 116 µF capacitor is driven by a sinusoidal source of 25 V rms at 1487 Hz; rms voltage across the inductor in V.
11. a series circuit of a 217 Ω resistor, a 821 mH inductor and a 32 µF capacitor is driven by a sinusoidal source of 33 V rms at 90 Hz; rms current in A.
12. a series circuit of a 256 Ω resistor, a 881 mH inductor and a 156 µF capacitor is driven by a sinusoidal source of 149 V rms at 308 Hz; average power in W.
13. a series circuit of a 100 Ω resistor, a 815 mH inductor and a 26 µF capacitor is driven by a sinusoidal source of 85 V rms at 50 Hz; average power in W.
14. a series circuit of a 186 Ω resistor, a 692 mH inductor and a 55 µF capacitor is driven by a sinusoidal source of 141 V rms at 50 Hz; average power in W.
15. a series circuit of a 270 Ω resistor, a 426 mH inductor and a 74 µF capacitor is driven by a sinusoidal source of 47 V rms at 50 Hz; average power in W.

Give the 15 requested values, each with 4 significant figures, in the order listed, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `52.2224,160.051,0.832724,83.6226,7.58221,37.5896,3.83835,-18.1668,10.7165,24.9877,0.0712738,1.91941,25.9403,61.5861,7.34993` (`list (rel_tol=0.002)`)

#### 2. `ladder_v3_rung_2/capacitors` — Charge sharing between capacitors

**Domain:** `capacitors` · **Source:** own generator (answer computed by code) · **Generator:** `r2_charge_sharing` (`number of cases K=26`, seed `100`) · **Selection:** mean 16950 tok, CV 0.127, correct 5/5

```text
Capacitors. In each of the following 26 independent situations the capacitors are ideal and isolated, and the connecting wires have negligible capacitance; find the requested quantity:
1. a 60.5 µF capacitor charged to 297 V and a 67.1 µF capacitor charged to 298 V are disconnected from their sources and then connected to each other, positive plate to positive plate; energy dissipated in the connection in mJ.
2. a 3.0 µF capacitor charged to 86 V and a 63.8 µF capacitor charged to 254 V are disconnected from their sources and then connected to each other, positive plate of each to the negative plate of the other; magnitude of the final common voltage in V.
3. a 25.2 µF capacitor charged to 203 V and a 92.7 µF capacitor charged to 51 V are disconnected from their sources and then connected to each other, positive plate of each to the negative plate of the other; magnitude of the final common voltage in V.
4. a 87.0 µF capacitor charged to 189 V and a 53.8 µF capacitor charged to 145 V are disconnected from their sources and then connected to each other, positive plate of each to the negative plate of the other; energy dissipated in the connection in mJ.
5. a 86.2 µF capacitor charged to 37 V and a 70.5 µF capacitor charged to 325 V are disconnected from their sources and then connected to each other, positive plate to positive plate; energy dissipated in the connection in mJ.
6. a 47.9 µF capacitor charged to 122 V and a 1.0 µF capacitor charged to 359 V are disconnected from their sources and then connected to each other, positive plate to positive plate; magnitude of the final common voltage in V.
7. a 40.6 µF capacitor charged to 223 V and a 77.8 µF capacitor charged to 9 V are disconnected from their sources and then connected to each other, positive plate of each to the negative plate of the other; magnitude of the final common voltage in V.
8. a 70.7 µF capacitor charged to 150 V and a 40.4 µF capacitor charged to 161 V are disconnected from their sources and then connected to each other, positive plate of each to the negative plate of the other; energy dissipated in the connection in mJ.
9. a 59.8 µF capacitor charged to 363 V and a 57.9 µF capacitor charged to 87 V are disconnected from their sources and then connected to each other, positive plate of each to the negative plate of the other; magnitude of the final common voltage in V.
10. a 34.9 µF capacitor charged to 102 V and a 78.9 µF capacitor charged to 319 V are disconnected from their sources and then connected to each other, positive plate of each to the negative plate of the other; energy dissipated in the connection in mJ.
11. a 92.2 µF capacitor charged to 367 V and a 96.8 µF capacitor charged to 160 V are disconnected from their sources and then connected to each other, positive plate to positive plate; energy dissipated in the connection in mJ.
12. a 58.0 µF capacitor charged to 19 V and a 31.4 µF capacitor charged to 118 V are disconnected from their sources and then connected to each other, positive plate to positive plate; magnitude of the final common voltage in V.
13. a 43.3 µF capacitor charged to 10 V and a 34.5 µF capacitor charged to 72 V are disconnected from their sources and then connected to each other, positive plate of each to the negative plate of the other; magnitude of the final common voltage in V.
14. a 74.1 µF capacitor charged to 290 V and a 53.4 µF capacitor charged to 352 V are disconnected from their sources and then connected to each other, positive plate of each to the negative plate of the other; energy dissipated in the connection in mJ.
15. a 18.5 µF capacitor charged to 265 V and a 25.6 µF capacitor charged to 358 V are disconnected from their sources and then connected to each other, positive plate of each to the negative plate of the other; magnitude of the final common voltage in V.
16. a 54.4 µF capacitor charged to 239 V and a 63.3 µF capacitor charged to 378 V are disconnected from their sources and then connected to each other, positive plate of each to the negative plate of the other; magnitude of the final common voltage in V.
17. a 69.4 µF capacitor charged to 302 V and a 22.2 µF capacitor charged to 246 V are disconnected from their sources and then connected to each other, positive plate of each to the negative plate of the other; magnitude of the final common voltage in V.
18. a 80.4 µF capacitor charged to 366 V and a 40.0 µF capacitor charged to 7 V are disconnected from their sources and then connected to each other, positive plate to positive plate; magnitude of the final common voltage in V.
19. a 50.4 µF capacitor charged to 184 V and a 67.9 µF capacitor charged to 36 V are disconnected from their sources and then connected to each other, positive plate of each to the negative plate of the other; energy dissipated in the connection in mJ.
20. a 24.2 µF capacitor charged to 21 V and a 66.7 µF capacitor charged to 83 V are disconnected from their sources and then connected to each other, positive plate to positive plate; magnitude of the final common voltage in V.
21. a 13.9 µF capacitor charged to 104 V and a 78.0 µF capacitor charged to 280 V are disconnected from their sources and then connected to each other, positive plate to positive plate; energy dissipated in the connection in mJ.
22. a 74.3 µF capacitor charged to 103 V and a 64.6 µF capacitor charged to 116 V are disconnected from their sources and then connected to each other, positive plate of each to the negative plate of the other; energy dissipated in the connection in mJ.
23. a 61.7 µF capacitor charged to 50 V and a 43.2 µF capacitor charged to 356 V are disconnected from their sources and then connected to each other, positive plate to positive plate; energy dissipated in the connection in mJ.
24. a 18.7 µF capacitor charged to 248 V and a 76.1 µF capacitor charged to 11 V are disconnected from their sources and then connected to each other, positive plate to positive plate; magnitude of the final common voltage in V.
25. a 16.5 µF capacitor charged to 238 V and a 64.2 µF capacitor charged to 332 V are disconnected from their sources and then connected to each other, positive plate to positive plate; energy dissipated in the connection in mJ.
26. a 61.3 µF capacitor charged to 271 V and a 58.7 µF capacitor charged to 392 V are disconnected from their sources and then connected to each other, positive plate of each to the negative plate of the other; magnitude of the final common voltage in V.

Give the 26 requested values, each with 4 significant figures, in the order listed, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `0.0159073,238.731,3.29008,1854.22,1608.36,126.847,70.5541,1243.3,141.632,2144.34,1011.71,53.7718,26.3625,6395.72,96.6508,92.8275,169.188,246.731,700.053,66.4939,182.721,828.662,1189.61,57.75,57.9924,53.3175` (`list (rel_tol=0.002)`)

#### 3. `ladder_v3_rung_2/em_induction` — Electromagnetic induction

**Domain:** `em_induction` · **Source:** own generator (answer computed by code) · **Generator:** `r2_induction` (`number of cases K=19`, seed `100`) · **Selection:** mean 22585 tok, CV 0.111, correct 5/5

```text
Electromagnetic induction. In each of the following 19 independent situations find the requested quantity (ignore self-inductance):
1. a conducting rod of length 1.31 m slides at a constant 7.2 m/s along two parallel rails joined by a 17.0 Ω resistor (other resistances negligible), in a uniform 1.16 T field perpendicular to the plane of the rails; magnitude of the magnetic force on the rod in N.
2. a flat coil of 352 turns and area 313 cm² rotates at 15 revolutions per second about an axis perpendicular to a uniform 0.55 T magnetic field; at t = 0 the plane of the coil is perpendicular to the field; magnitude of the induced emf in V at t = 0.078 s.
3. a flat coil of 232 turns and area 352 cm² lies perpendicular to a uniform magnetic field B(t) = 0.29·sin(2π·106·t) T (t in s); magnitude of the induced emf in V at t = 0.064 s.
4. a flat coil of 365 turns and area 86 cm² rotates at 6 revolutions per second about an axis perpendicular to a uniform 0.46 T magnetic field; at t = 0 the plane of the coil is perpendicular to the field; magnitude of the induced emf in V at t = 0.099 s.
5. a conducting rod of length 0.41 m slides at a constant 13.1 m/s along two parallel rails joined by a 6.5 Ω resistor (other resistances negligible), in a uniform 0.1 T field perpendicular to the plane of the rails; magnitude of the magnetic force on the rod in N.
6. a flat coil of 303 turns and area 396 cm² (resistance 32 Ω, ends joined) lies perpendicular to a uniform magnetic field that changes at a constant rate of 0.8 T/s; magnitude of the induced current in A.
7. a flat coil of 363 turns and area 204 cm² lies perpendicular to a uniform magnetic field B(t) = 0.6·sin(2π·54·t) T (t in s); magnitude of the induced emf in V at t = 0.065 s.
8. a flat coil of 246 turns and area 370 cm² rotates at 59 revolutions per second about an axis perpendicular to a uniform 0.55 T magnetic field; at t = 0 the plane of the coil is perpendicular to the field; magnitude of the induced emf in V at t = 0.042 s.
9. a flat coil of 121 turns and area 245 cm² rotates at 12 revolutions per second about an axis perpendicular to a uniform 0.46 T magnetic field; at t = 0 the plane of the coil is perpendicular to the field; magnitude of the induced emf in V at t = 0.049 s.
10. a conducting rod of length 0.5 m slides at a constant 6.3 m/s along two parallel rails joined by a 2.0 Ω resistor (other resistances negligible), in a uniform 0.2 T field perpendicular to the plane of the rails; magnitude of the magnetic force on the rod in N.
11. a flat coil of 144 turns and area 280 cm² (resistance 19 Ω, ends joined) lies perpendicular to a uniform magnetic field that changes at a constant rate of 0.8 T/s; magnitude of the induced current in A.
12. a flat coil of 331 turns and area 367 cm² rotates at 30 revolutions per second about an axis perpendicular to a uniform 0.68 T magnetic field; at t = 0 the plane of the coil is perpendicular to the field; magnitude of the induced emf in V at t = 0.012 s.
13. a conducting rod of length 0.2 m slides at a constant 16.4 m/s along two parallel rails joined by a 17.0 Ω resistor (other resistances negligible), in a uniform 0.24 T field perpendicular to the plane of the rails; magnitude of the magnetic force on the rod in N.
14. a conducting rod of length 0.41 m slides at a constant 10.8 m/s along two parallel rails joined by a 18.0 Ω resistor (other resistances negligible), in a uniform 0.82 T field perpendicular to the plane of the rails; magnitude of the magnetic force on the rod in N.
15. a conducting rod of length 1.19 m slides at a constant 6.7 m/s along two parallel rails joined by a 20.0 Ω resistor (other resistances negligible), in a uniform 0.71 T field perpendicular to the plane of the rails; magnitude of the magnetic force on the rod in N.
16. a conducting rod of length 0.65 m slides at a constant 0.5 m/s along two parallel rails joined by a 11.5 Ω resistor (other resistances negligible), in a uniform 0.7 T field perpendicular to the plane of the rails; magnitude of the magnetic force on the rod in N.
17. a flat coil of 318 turns and area 389 cm² rotates at 79 revolutions per second about an axis perpendicular to a uniform 0.48 T magnetic field; at t = 0 the plane of the coil is perpendicular to the field; magnitude of the induced emf in V at t = 0.051 s.
18. a flat coil of 37 turns and area 175 cm² (resistance 42 Ω, ends joined) lies perpendicular to a uniform magnetic field that changes at a constant rate of 0.04 T/s; magnitude of the induced current in A.
19. a flat coil of 286 turns and area 314 cm² lies perpendicular to a uniform magnetic field B(t) = 0.34·sin(2π·93·t) T (t in s); magnitude of the induced emf in V at t = 0.029 s.

Give the 19 requested values, each with 4 significant figures, in the order listed, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `0.978007,500.469,334.399,30.3137,0.00338786,0.29997,1504.54,255.711,53.9976,0.0315,0.169768,1199.73,0.00222268,0.0678183,0.239142,0.00900109,534.068,0.000616667,583.225` (`list (rel_tol=0.002)`)

#### 4. `ladder_v3_rung_2/gravitation` — Satellite orbits

**Domain:** `gravitation` · **Source:** own generator (answer computed by code) · **Generator:** `r2_orbits` (`number of cases K=14`, seed `100`) · **Selection:** mean 24917 tok, CV 0.234, correct 4/5

```text
Gravitation and orbits (G = 6.674·10^-11 N·m²/kg², bodies are spherical, altitudes are measured from the surface). In each of the following 14 independent situations find the requested quantity:
1. a satellite around planet F (mass 86.8·10^24 kg, radius 25362 km) moves on a circular orbit at an altitude of 40282 km; orbital period in minutes.
2. a satellite around planet F (mass 86.8·10^24 kg, radius 25362 km) moves on an elliptical orbit with lowest altitude 28525 km and highest altitude 87279 km; orbital period in minutes.
3. a satellite around moon D (mass 0.0735·10^24 kg, radius 1737 km) moves on a circular orbit at an altitude of 2199 km; speed at the highest point of the orbit in km/s.
4. a satellite around planet G (mass 568·10^24 kg, radius 58232 km) moves on an elliptical orbit with lowest altitude 41659 km and highest altitude 123234 km; speed at the lowest point of the orbit in km/s.
5. a satellite around planet A (mass 5.97·10^24 kg, radius 6371 km) moves on an elliptical orbit with lowest altitude 2978 km and highest altitude 15339 km; speed at the highest point of the orbit in km/s.
6. a satellite around planet A (mass 5.97·10^24 kg, radius 6371 km) moves on a circular orbit at an altitude of 1518 km; orbital period in minutes.
7. a satellite around planet C (mass 4.87·10^24 kg, radius 6052 km) moves on an elliptical orbit with lowest altitude 2183 km and highest altitude 4115 km; orbital period in minutes.
8. a satellite around planet A (mass 5.97·10^24 kg, radius 6371 km) moves on a circular orbit at an altitude of 961 km; orbital period in minutes.
9. a satellite around planet E (mass 1898·10^24 kg, radius 69911 km) moves on a circular orbit at an altitude of 52752 km; orbital period in minutes.
10. a satellite around planet C (mass 4.87·10^24 kg, radius 6052 km) moves on an elliptical orbit with lowest altitude 197 km and highest altitude 4566 km; speed at the lowest point of the orbit in km/s.
11. a satellite around planet G (mass 568·10^24 kg, radius 58232 km) moves on an elliptical orbit with lowest altitude 57535 km and highest altitude 212494 km; speed at the lowest point of the orbit in km/s.
12. a satellite around planet F (mass 86.8·10^24 kg, radius 25362 km) moves on an elliptical orbit with lowest altitude 31168 km and highest altitude 94700 km; orbital period in minutes.
13. a satellite around planet G (mass 568·10^24 kg, radius 58232 km) moves on an elliptical orbit with lowest altitude 34478 km and highest altitude 144894 km; speed at the highest point of the orbit in km/s.
14. a satellite around planet C (mass 4.87·10^24 kg, radius 6052 km) moves on an elliptical orbit with lowest altitude 2415 km and highest altitude 3040 km; orbital period in minutes.

Give the 14 requested values, each with 4 significant figures, in the order listed, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `731.759,1045.35,1.11637,22.1252,3.32395,116.247,162.115,104.155,399.722,8.09226,21.4183,1141.53,10.8153,151.104` (`list (rel_tol=0.002)`)

#### 5. `ladder_v3_rung_2/hydrostatics` — Buoyancy and Archimedes' principle

**Domain:** `hydrostatics` · **Source:** own generator (answer computed by code) · **Generator:** `r2_buoyancy` (`number of cases K=65`, seed `100`) · **Selection:** mean 16284 tok, CV 0.08, correct 5/5

```text
Hydrostatics and buoyancy (g = 9.8 m/s², liquids at rest, strings are massless). In each of the following 65 independent situations find the requested quantity:
1. a solid cube of edge 25 cm and density 915 kg/m³ floats upright at the interface between a lower liquid of density 1000 kg/m³ and a deep upper layer of oil of density 700 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
2. a solid cube of edge 17 cm and density 967 kg/m³ floats upright at the interface between a lower liquid of density 1260 kg/m³ and a deep upper layer of oil of density 700 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
3. a solid cube of edge 15 cm and density 973 kg/m³ floats upright at the interface between a lower liquid of density 1025 kg/m³ and a deep upper layer of oil of density 789 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
4. a 5.49 kg solid cork body (density 240 kg/m³) is held fully submerged in olive oil (density 910 kg/m³) by a string tied to the bottom of the container; tension in the string in N.
5. a 7.83 kg solid granite body (density 2750 kg/m³) rests on the bottom of a container of glycerine (density 1260 kg/m³), fully submerged; normal force from the bottom on the body in N.
6. a solid cube of edge 8 cm and density 784 kg/m³ floats upright at the interface between a lower liquid of density 1000 kg/m³ and a deep upper layer of oil of density 700 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
7. a solid polyethylene cube (density 940 kg/m³) of edge 42 cm floats upright in mercury (density 13600 kg/m³); depth of the bottom face below the liquid surface in cm.
8. a 4.99 kg solid granite body (density 2750 kg/m³) rests on the bottom of a container of olive oil (density 910 kg/m³), fully submerged; normal force from the bottom on the body in N.
9. a solid cube of edge 21 cm and density 1000 kg/m³ floats upright at the interface between a lower liquid of density 1025 kg/m³ and a deep upper layer of oil of density 850 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
10. a 5.62 kg solid copper body (density 8960 kg/m³) is held fully submerged in glycerine (density 1260 kg/m³) by a string from above; tension in the string in N.
11. a solid cube of edge 12 cm and density 1106 kg/m³ floats upright at the interface between a lower liquid of density 1260 kg/m³ and a deep upper layer of oil of density 789 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
12. a solid cube of edge 24 cm and density 954 kg/m³ floats upright at the interface between a lower liquid of density 1025 kg/m³ and a deep upper layer of oil of density 789 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
13. a 7.27 kg solid cork body (density 240 kg/m³) is held fully submerged in sea water (density 1025 kg/m³) by a string tied to the bottom of the container; tension in the string in N.
14. a solid cube of edge 29 cm and density 979 kg/m³ floats upright at the interface between a lower liquid of density 1000 kg/m³ and a deep upper layer of oil of density 910 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
15. a solid cube of edge 17 cm and density 822 kg/m³ floats upright at the interface between a lower liquid of density 1000 kg/m³ and a deep upper layer of oil of density 789 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
16. a 7.47 kg solid granite body (density 2750 kg/m³) rests on the bottom of a container of olive oil (density 910 kg/m³), fully submerged; normal force from the bottom on the body in N.
17. a 3.84 kg solid aluminium body (density 2700 kg/m³) rests on the bottom of a container of olive oil (density 910 kg/m³), fully submerged; normal force from the bottom on the body in N.
18. a 7.26 kg solid aluminium body (density 2700 kg/m³) rests on the bottom of a container of glycerine (density 1260 kg/m³), fully submerged; normal force from the bottom on the body in N.
19. a 8.16 kg solid oak body (density 750 kg/m³) is held fully submerged in olive oil (density 910 kg/m³) by a string tied to the bottom of the container; tension in the string in N.
20. a 7.06 kg solid granite body (density 2750 kg/m³) is held fully submerged in ethanol (density 789 kg/m³) by a string from above; tension in the string in N.
21. a solid oak cube (density 750 kg/m³) of edge 7 cm floats upright in sea water (density 1025 kg/m³); depth of the bottom face below the liquid surface in cm.
22. a solid oak cube (density 750 kg/m³) of edge 20 cm floats upright in ethanol (density 789 kg/m³); depth of the bottom face below the liquid surface in cm.
23. a 8.82 kg solid granite body (density 2750 kg/m³) is held fully submerged in glycerine (density 1260 kg/m³) by a string from above; tension in the string in N.
24. a solid cube of edge 15 cm and density 901 kg/m³ floats upright at the interface between a lower liquid of density 1025 kg/m³ and a deep upper layer of oil of density 789 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
25. a 2.62 kg solid oak body (density 750 kg/m³) is held fully submerged in sea water (density 1025 kg/m³) by a string tied to the bottom of the container; tension in the string in N.
26. a 3.49 kg solid oak body (density 750 kg/m³) is held fully submerged in sea water (density 1025 kg/m³) by a string tied to the bottom of the container; tension in the string in N.
27. a 4.1 kg solid ice body (density 917 kg/m³) is held fully submerged in sea water (density 1025 kg/m³) by a string tied to the bottom of the container; tension in the string in N.
28. a 1.03 kg solid lead body (density 11340 kg/m³) rests on the bottom of a container of sea water (density 1025 kg/m³), fully submerged; normal force from the bottom on the body in N.
29. a solid ice cube (density 917 kg/m³) of edge 5 cm floats upright in sea water (density 1025 kg/m³); depth of the bottom face below the liquid surface in cm.
30. a solid cube of edge 8 cm and density 969 kg/m³ floats upright at the interface between a lower liquid of density 1000 kg/m³ and a deep upper layer of oil of density 910 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
31. a 3.13 kg solid lead body (density 11340 kg/m³) rests on the bottom of a container of ethanol (density 789 kg/m³), fully submerged; normal force from the bottom on the body in N.
32. a 6.56 kg solid pine wood body (density 500 kg/m³) is held fully submerged in ethanol (density 789 kg/m³) by a string tied to the bottom of the container; tension in the string in N.
33. a 2.89 kg solid lead body (density 11340 kg/m³) rests on the bottom of a container of glycerine (density 1260 kg/m³), fully submerged; normal force from the bottom on the body in N.
34. a 8.0 kg solid copper body (density 8960 kg/m³) rests on the bottom of a container of water (density 1000 kg/m³), fully submerged; normal force from the bottom on the body in N.
35. a 5.37 kg solid aluminium body (density 2700 kg/m³) rests on the bottom of a container of glycerine (density 1260 kg/m³), fully submerged; normal force from the bottom on the body in N.
36. a solid cube of edge 14 cm and density 1004 kg/m³ floats upright at the interface between a lower liquid of density 1025 kg/m³ and a deep upper layer of oil of density 910 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
37. a 8.44 kg solid oak body (density 750 kg/m³) is held fully submerged in olive oil (density 910 kg/m³) by a string tied to the bottom of the container; tension in the string in N.
38. a 5.43 kg solid pine wood body (density 500 kg/m³) is held fully submerged in ethanol (density 789 kg/m³) by a string tied to the bottom of the container; tension in the string in N.
39. a solid oak cube (density 750 kg/m³) of edge 60 cm floats upright in mercury (density 13600 kg/m³); depth of the bottom face below the liquid surface in cm.
40. a solid pine wood cube (density 500 kg/m³) of edge 19 cm floats upright in sea water (density 1025 kg/m³); depth of the bottom face below the liquid surface in cm.
41. a 5.32 kg solid lead body (density 11340 kg/m³) rests on the bottom of a container of glycerine (density 1260 kg/m³), fully submerged; normal force from the bottom on the body in N.
42. a 0.31 kg solid aluminium body (density 2700 kg/m³) rests on the bottom of a container of sea water (density 1025 kg/m³), fully submerged; normal force from the bottom on the body in N.
43. a solid oak cube (density 750 kg/m³) of edge 48 cm floats upright in olive oil (density 910 kg/m³); depth of the bottom face below the liquid surface in cm.
44. a 8.91 kg solid ice body (density 917 kg/m³) is held fully submerged in ethanol (density 789 kg/m³) by a string from above; tension in the string in N.
45. a 8.06 kg solid aluminium body (density 2700 kg/m³) rests on the bottom of a container of glycerine (density 1260 kg/m³), fully submerged; normal force from the bottom on the body in N.
46. a solid ice cube (density 917 kg/m³) of edge 15 cm floats upright in glycerine (density 1260 kg/m³); depth of the bottom face below the liquid surface in cm.
47. a 6.82 kg solid granite body (density 2750 kg/m³) rests on the bottom of a container of olive oil (density 910 kg/m³), fully submerged; normal force from the bottom on the body in N.
48. a solid cube of edge 40 cm and density 849 kg/m³ floats upright at the interface between a lower liquid of density 1260 kg/m³ and a deep upper layer of oil of density 789 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
49. a 7.75 kg solid lead body (density 11340 kg/m³) is held fully submerged in ethanol (density 789 kg/m³) by a string from above; tension in the string in N.
50. a 8.12 kg solid lead body (density 11340 kg/m³) rests on the bottom of a container of glycerine (density 1260 kg/m³), fully submerged; normal force from the bottom on the body in N.
51. a solid polyethylene cube (density 940 kg/m³) of edge 13 cm floats upright in glycerine (density 1260 kg/m³); depth of the bottom face below the liquid surface in cm.
52. a solid cube of edge 33 cm and density 985 kg/m³ floats upright at the interface between a lower liquid of density 1025 kg/m³ and a deep upper layer of oil of density 850 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
53. a 2.11 kg solid copper body (density 8960 kg/m³) rests on the bottom of a container of ethanol (density 789 kg/m³), fully submerged; normal force from the bottom on the body in N.
54. a 7.63 kg solid iron body (density 7870 kg/m³) is held fully submerged in water (density 1000 kg/m³) by a string from above; tension in the string in N.
55. a solid cube of edge 21 cm and density 903 kg/m³ floats upright at the interface between a lower liquid of density 1025 kg/m³ and a deep upper layer of oil of density 789 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
56. a solid ice cube (density 917 kg/m³) of edge 43 cm floats upright in glycerine (density 1260 kg/m³); depth of the bottom face below the liquid surface in cm.
57. a 8.06 kg solid ice body (density 917 kg/m³) is held fully submerged in ethanol (density 789 kg/m³) by a string from above; tension in the string in N.
58. a solid ice cube (density 917 kg/m³) of edge 22 cm floats upright in glycerine (density 1260 kg/m³); depth of the bottom face below the liquid surface in cm.
59. a solid cube of edge 13 cm and density 926 kg/m³ floats upright at the interface between a lower liquid of density 1025 kg/m³ and a deep upper layer of oil of density 789 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
60. a 8.85 kg solid ice body (density 917 kg/m³) is held fully submerged in ethanol (density 789 kg/m³) by a string from above; tension in the string in N.
61. a 4.04 kg solid iron body (density 7870 kg/m³) is held fully submerged in water (density 1000 kg/m³) by a string from above; tension in the string in N.
62. a solid ice cube (density 917 kg/m³) of edge 26 cm floats upright in glycerine (density 1260 kg/m³); depth of the bottom face below the liquid surface in cm.
63. a 7.65 kg solid pine wood body (density 500 kg/m³) is held fully submerged in ethanol (density 789 kg/m³) by a string tied to the bottom of the container; tension in the string in N.
64. a solid cube of edge 33 cm and density 1134 kg/m³ floats upright at the interface between a lower liquid of density 1260 kg/m³ and a deep upper layer of oil of density 789 kg/m³ (the cube is entirely below the top of the oil); depth of the cube's bottom face below the interface in cm.
65. a 3.04 kg solid aluminium body (density 2700 kg/m³) rests on the bottom of a container of water (density 1000 kg/m³), fully submerged; normal force from the bottom on the body in N.

Give the 65 requested values, each with 4 significant figures, in the order listed, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `17.9167,8.10536,11.6949,150.197,41.5759,2.24,2.90294,32.7199,18,47.3309,8.07643,16.7797,233.034,22.2333,2.65877,48.9815,24.9486,37.9456,17.0598,49.3373,5.12195,19.0114,46.8326,7.11864,9.41453,12.5407,4.73221,9.18162,4.47317,5.24444,28.5398,37.1585,25.1751,69.65,28.0672,11.4435,17.6452,30.7577,3.30882,9.26829,46.3431,1.88469,39.5604,12.1883,42.1269,10.9167,44.7194,5.09554,70.6656,70.7342,9.69841,25.4571,18.8571,65.2729,10.1441,31.2944,11.0256,16.0111,7.54661,12.1063,34.5613,18.9222,43.3327,24.172,18.7579` (`list (rel_tol=0.002)`)

#### 6. `ladder_v3_rung_2/kinetic_theory` — Kinetic theory of gases

**Domain:** `kinetic_theory` · **Source:** own generator (answer computed by code) · **Generator:** `r2_kinetic_gas` (`number of cases K=24`, seed `100`) · **Selection:** mean 26156 tok, CV 0.055, correct 5/5

```text
Kinetic theory of an ideal gas with a Maxwell speed distribution (k_B = 1.381·10^-23 J/K, N_A = 6.022·10^23 1/mol; the mean free path is λ = k_B·T / (√2·π·d²·p) and the collision frequency is the mean speed divided by λ). In each of the following 24 independent situations find the requested quantity:
1. carbon dioxide (molar mass 44.01 g/mol) at 1046 K; root-mean-square speed in m/s.
2. carbon dioxide (molar mass 44.01 g/mol) at 85 K; root-mean-square speed in m/s.
3. nitrogen (molar mass 28.01 g/mol) at 703 K; mean speed in m/s.
4. nitrogen (molar mass 28.01 g/mol) at 497 K, pressure 232 kPa, molecular diameter 3.7·10^-10 m; mean collision frequency of one molecule in units of 10^9 per second.
5. argon (molar mass 39.95 g/mol) at 382 K, pressure 437 kPa, molecular diameter 3.4·10^-10 m; mean free path in nm.
6. xenon (molar mass 131.3 g/mol) at 454 K, pressure 84 kPa, molecular diameter 4.9·10^-10 m; mean collision frequency of one molecule in units of 10^9 per second.
7. xenon (molar mass 131.3 g/mol) at 444 K; root-mean-square speed in m/s.
8. nitrogen (molar mass 28.01 g/mol) at 1027 K, pressure 264 kPa, molecular diameter 3.7·10^-10 m; mean free path in nm.
9. argon (molar mass 39.95 g/mol) at 242 K, pressure 316 kPa, molecular diameter 3.4·10^-10 m; mean collision frequency of one molecule in units of 10^9 per second.
10. oxygen (molar mass 32.0 g/mol) at 112 K; root-mean-square speed in m/s.
11. methane (molar mass 16.04 g/mol) at 991 K; most probable speed in m/s.
12. xenon (molar mass 131.3 g/mol) at 678 K; mean speed in m/s.
13. helium (molar mass 4.003 g/mol) at 941 K; mean speed in m/s.
14. argon (molar mass 39.95 g/mol) at 716 K, pressure 142 kPa, molecular diameter 3.4·10^-10 m; mean collision frequency of one molecule in units of 10^9 per second.
15. methane (molar mass 16.04 g/mol) at 760 K; root-mean-square speed in m/s.
16. neon (molar mass 20.18 g/mol) at 519 K, pressure 405 kPa, molecular diameter 2.6·10^-10 m; mean free path in nm.
17. xenon (molar mass 131.3 g/mol) at 470 K; most probable speed in m/s.
18. neon (molar mass 20.18 g/mol) at 920 K; root-mean-square speed in m/s.
19. hydrogen (molar mass 2.016 g/mol) at 189 K; root-mean-square speed in m/s.
20. xenon (molar mass 131.3 g/mol) at 759 K, pressure 153 kPa, molecular diameter 4.9·10^-10 m; mean free path in nm.
21. hydrogen (molar mass 2.016 g/mol) at 918 K; root-mean-square speed in m/s.
22. nitrogen (molar mass 28.01 g/mol) at 388 K, pressure 377 kPa, molecular diameter 3.7·10^-10 m; mean collision frequency of one molecule in units of 10^9 per second.
23. neon (molar mass 20.18 g/mol) at 1052 K, pressure 307 kPa, molecular diameter 2.6·10^-10 m; mean collision frequency of one molecule in units of 10^9 per second.
24. helium (molar mass 4.003 g/mol) at 401 K; mean speed in m/s.

Give the 24 requested values, each with 4 significant figures, in the order listed, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `770.048,219.514,729.052,12.6027,23.5046,3.8674,290.46,88.3267,17.3935,295.503,1013.72,330.689,2231.2,4.54401,1087.26,58.9243,244.005,1066.5,1529.37,64.2225,3370.57,23.1783,6.66845,1456.52` (`list (rel_tol=0.002)`)

#### 7. `ladder_v3_rung_2/oscillations` — Damped and driven oscillations

**Domain:** `oscillations` · **Source:** own generator (answer computed by code) · **Generator:** `r2_oscillations` (`number of cases K=9`, seed `100`) · **Selection:** mean 19529 tok, CV 0.245, correct 5/5

```text
Oscillations. In each of the following 9 independent situations the motion is one-dimensional and x is measured from the equilibrium position; find the requested quantity:
1. a 0.1 kg mass on a spring of stiffness 221 N/m with a linear damping force −1.98·v (N, v in m/s) is released from rest at x = 0.23 m; position x in m at t = 0.22 s.
2. a 3.2 kg mass on a spring of stiffness 371 N/m with a linear damping force −31.12·v is driven by the force 34·cos(6.3·t) N; amplitude of the steady-state oscillation in m.
3. a 1.6 kg mass on a spring of stiffness 309 N/m with a linear damping force −13.78·v (N, v in m/s) is released from rest at x = 0.24 m; position x in m at t = 0.65 s.
4. a 1.0 kg mass on a spring of stiffness 285 N/m with a linear damping force −4.41·v (N, v in m/s) is released from rest at x = 0.3 m; position x in m at t = 0.06 s.
5. a 1.0 kg mass on a spring of stiffness 104 N/m with a linear damping force −5.21·v (N, v in m/s) is released from rest at x = 0.14 m; position x in m at t = 0.4 s.
6. a 1.1 kg mass on a spring of stiffness 87 N/m with a linear damping force −1.65·v is driven by the force 6·cos(12.9·t) N; amplitude of the steady-state oscillation in m.
7. a 0.4 kg mass on a spring of stiffness 128 N/m with a linear damping force −3.69·v is driven by the force 5·cos(13.4·t) N; amplitude of the steady-state oscillation in m.
8. a 0.5 kg mass on a spring of stiffness 375 N/m with a linear damping force −5.16·v is driven by the force 37·cos(28.9·t) N; amplitude of the steady-state oscillation in m.
9. a 1.2 kg mass on a spring of stiffness 380 N/m with a linear damping force −16.39·v is driven by the force 43·cos(10.3·t) N; amplitude of the steady-state oscillation in m.

Give the 9 requested values, each with 4 significant figures, in the order listed, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-0.0237178,0.108626,-0.00625598,0.17028,-0.0437061,0.0609873,0.0668114,0.23857,0.141496` (`list (rel_tol=0.002)`)

#### 8. `ladder_v3_rung_2/photoelectric` — Photoelectric effect

**Domain:** `photoelectric` · **Source:** own generator (answer computed by code) · **Generator:** `r2_photoelectric` (`number of cases K=42`, seed `100`) · **Selection:** mean 21345 tok, CV 0.209, correct 5/5

```text
Photoelectric effect (h = 6.626·10^-34 J·s, c = 2.998·10^8 m/s, e = 1.602·10^-19 C, electron mass 9.109·10^-31 kg; non-relativistic electrons). In each of the following 42 independent situations find the requested quantity:
1. light of wavelength 159 nm falls on platinum (work function 5.65 eV); maximum speed of the emitted electrons in km/s.
2. light of wavelength 406 nm falls on sodium (work function 2.36 eV); threshold (cut-off) wavelength of the metal in nm.
3. light of wavelength 139 nm falls on aluminium (work function 4.08 eV); de Broglie wavelength of the fastest emitted electrons in nm.
4. light of wavelength 222 nm falls on silver (work function 4.73 eV); de Broglie wavelength of the fastest emitted electrons in nm.
5. light of wavelength 234 nm falls on sodium (work function 2.36 eV); de Broglie wavelength of the fastest emitted electrons in nm.
6. light of wavelength 126 nm falls on copper (work function 4.65 eV); threshold (cut-off) wavelength of the metal in nm.
7. light of wavelength 173 nm falls on iron (work function 4.5 eV); stopping potential in V.
8. light of wavelength 158 nm falls on platinum (work function 5.65 eV); maximum speed of the emitted electrons in km/s.
9. light of wavelength 193 nm falls on nickel (work function 5.01 eV); threshold (cut-off) wavelength of the metal in nm.
10. light of wavelength 218 nm falls on aluminium (work function 4.08 eV); maximum speed of the emitted electrons in km/s.
11. light of wavelength 325 nm falls on sodium (work function 2.36 eV); threshold (cut-off) wavelength of the metal in nm.
12. light of wavelength 114 nm falls on platinum (work function 5.65 eV); maximum speed of the emitted electrons in km/s.
13. light of wavelength 256 nm falls on aluminium (work function 4.08 eV); threshold (cut-off) wavelength of the metal in nm.
14. light of wavelength 217 nm falls on aluminium (work function 4.08 eV); maximum speed of the emitted electrons in km/s.
15. light of wavelength 228 nm falls on copper (work function 4.65 eV); de Broglie wavelength of the fastest emitted electrons in nm.
16. light of wavelength 105 nm falls on nickel (work function 5.01 eV); threshold (cut-off) wavelength of the metal in nm.
17. light of wavelength 126 nm falls on iron (work function 4.5 eV); threshold (cut-off) wavelength of the metal in nm.
18. light of wavelength 199 nm falls on gold (work function 5.1 eV); stopping potential in V.
19. light of wavelength 187 nm falls on calcium (work function 2.87 eV); de Broglie wavelength of the fastest emitted electrons in nm.
20. light of wavelength 485 nm falls on potassium (work function 2.3 eV); stopping potential in V.
21. light of wavelength 207 nm falls on silver (work function 4.73 eV); threshold (cut-off) wavelength of the metal in nm.
22. light of wavelength 140 nm falls on copper (work function 4.65 eV); threshold (cut-off) wavelength of the metal in nm.
23. light of wavelength 230 nm falls on copper (work function 4.65 eV); de Broglie wavelength of the fastest emitted electrons in nm.
24. light of wavelength 188 nm falls on gold (work function 5.1 eV); maximum speed of the emitted electrons in km/s.
25. light of wavelength 213 nm falls on magnesium (work function 3.66 eV); threshold (cut-off) wavelength of the metal in nm.
26. light of wavelength 183 nm falls on zinc (work function 4.33 eV); de Broglie wavelength of the fastest emitted electrons in nm.
27. light of wavelength 160 nm falls on copper (work function 4.65 eV); de Broglie wavelength of the fastest emitted electrons in nm.
28. light of wavelength 171 nm falls on iron (work function 4.5 eV); stopping potential in V.
29. light of wavelength 387 nm falls on calcium (work function 2.87 eV); maximum speed of the emitted electrons in km/s.
30. light of wavelength 277 nm falls on magnesium (work function 3.66 eV); maximum speed of the emitted electrons in km/s.
31. light of wavelength 475 nm falls on sodium (work function 2.36 eV); de Broglie wavelength of the fastest emitted electrons in nm.
32. light of wavelength 223 nm falls on calcium (work function 2.87 eV); de Broglie wavelength of the fastest emitted electrons in nm.
33. light of wavelength 124 nm falls on potassium (work function 2.3 eV); stopping potential in V.
34. light of wavelength 119 nm falls on iron (work function 4.5 eV); de Broglie wavelength of the fastest emitted electrons in nm.
35. light of wavelength 227 nm falls on aluminium (work function 4.08 eV); threshold (cut-off) wavelength of the metal in nm.
36. light of wavelength 225 nm falls on aluminium (work function 4.08 eV); de Broglie wavelength of the fastest emitted electrons in nm.
37. light of wavelength 417 nm falls on caesium (work function 2.14 eV); threshold (cut-off) wavelength of the metal in nm.
38. light of wavelength 139 nm falls on nickel (work function 5.01 eV); threshold (cut-off) wavelength of the metal in nm.
39. light of wavelength 448 nm falls on potassium (work function 2.3 eV); maximum speed of the emitted electrons in km/s.
40. light of wavelength 120 nm falls on copper (work function 4.65 eV); stopping potential in V.
41. light of wavelength 172 nm falls on zinc (work function 4.33 eV); de Broglie wavelength of the fastest emitted electrons in nm.
42. light of wavelength 242 nm falls on magnesium (work function 3.66 eV); threshold (cut-off) wavelength of the metal in nm.

Give the 42 requested values, each with 4 significant figures, in the order listed, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `869.363,525.422,0.557455,1.32599,0.715419,266.666,2.66761,879.291,247.504,752.076,525.422,1355.95,303.921,758.181,1.38117,247.504,275.555,1.13114,0.632438,0.256694,262.156,266.666,1.42454,725.332,338.797,0.784237,0.696611,2.75144,342.82,535.914,2.45047,0.747741,7.69997,0.504085,303.921,1.02526,579.438,247.504,405.662,5.68331,0.722816,338.797` (`list (rel_tol=0.002)`)

#### 9. `ladder_v3_rung_2/polarisation` — Chain of polarisers

**Domain:** `polarisation` · **Source:** own generator (answer computed by code) · **Generator:** `r2_polarisers` (`number of polarisers N=73`, seed `100`) · **Selection:** mean 23843 tok, CV 0.163, correct 5/5

```text
Unpolarised light of intensity 100 W/m² passes in turn through the following 73 linear polarisers (angles of the transmission axes measured from the same reference direction). Unless stated otherwise a polariser is ideal: it fully transmits light polarised along its axis and blocks the perpendicular component.
1. polariser with its transmission axis at 46°
2. polariser with its transmission axis at 62°
3. polariser with its transmission axis at 71°
4. polariser with its transmission axis at 73°, and it transmits only 97 % of the light polarised along its axis
5. polariser with its transmission axis at 83°
6. polariser with its transmission axis at 71°
7. polariser with its transmission axis at 73°, and it transmits only 98 % of the light polarised along its axis
8. polariser with its transmission axis at 82°
9. polariser with its transmission axis at 79°, and it transmits only 96 % of the light polarised along its axis
10. polariser with its transmission axis at 61°
11. polariser with its transmission axis at 55°
12. polariser with its transmission axis at 67°
13. polariser with its transmission axis at 84°, and it transmits only 94 % of the light polarised along its axis
14. polariser with its transmission axis at 85°
15. polariser with its transmission axis at 98°
16. polariser with its transmission axis at 83°, and it transmits only 93 % of the light polarised along its axis
17. polariser with its transmission axis at 97°
18. polariser with its transmission axis at 96°
19. polariser with its transmission axis at 77°
20. polariser with its transmission axis at 79°
21. polariser with its transmission axis at 94°
22. polariser with its transmission axis at 89°
23. polariser with its transmission axis at 90°
24. polariser with its transmission axis at 87°
25. polariser with its transmission axis at 92°, and it transmits only 95 % of the light polarised along its axis
26. polariser with its transmission axis at 107°
27. polariser with its transmission axis at 109°, and it transmits only 94 % of the light polarised along its axis
28. polariser with its transmission axis at 103°
29. polariser with its transmission axis at 90°, and it transmits only 98 % of the light polarised along its axis
30. polariser with its transmission axis at 71°
31. polariser with its transmission axis at 83°, and it transmits only 94 % of the light polarised along its axis
32. polariser with its transmission axis at 64°
33. polariser with its transmission axis at 79°
34. polariser with its transmission axis at 67°
35. polariser with its transmission axis at 54°
36. polariser with its transmission axis at 52°
37. polariser with its transmission axis at 55°
38. polariser with its transmission axis at 73°
39. polariser with its transmission axis at 92°
40. polariser with its transmission axis at 98°
41. polariser with its transmission axis at 95°
42. polariser with its transmission axis at 87°
43. polariser with its transmission axis at 103°
44. polariser with its transmission axis at 123°
45. polariser with its transmission axis at 127°, and it transmits only 97 % of the light polarised along its axis
46. polariser with its transmission axis at 109°
47. polariser with its transmission axis at 116°
48. polariser with its transmission axis at 136°
49. polariser with its transmission axis at 146°, and it transmits only 91 % of the light polarised along its axis
50. polariser with its transmission axis at 159°
51. polariser with its transmission axis at 150°
52. polariser with its transmission axis at 165°
53. polariser with its transmission axis at 172°
54. polariser with its transmission axis at 169°, and it transmits only 98 % of the light polarised along its axis
55. polariser with its transmission axis at 153°
56. polariser with its transmission axis at 164°
57. polariser with its transmission axis at 145°
58. polariser with its transmission axis at 134°
59. polariser with its transmission axis at 116°, and it transmits only 96 % of the light polarised along its axis
60. polariser with its transmission axis at 133°
61. polariser with its transmission axis at 152°
62. polariser with its transmission axis at 163°, and it transmits only 93 % of the light polarised along its axis
63. polariser with its transmission axis at 3°, and it transmits only 98 % of the light polarised along its axis
64. polariser with its transmission axis at 18°
65. polariser with its transmission axis at 4°
66. polariser with its transmission axis at 16°
67. polariser with its transmission axis at 7°
68. polariser with its transmission axis at 167°
69. polariser with its transmission axis at 158°
70. polariser with its transmission axis at 140°
71. polariser with its transmission axis at 129°
72. polariser with its transmission axis at 142°
73. polariser with its transmission axis at 138°

Give the intensity in W/m² of the light leaving polarisers 4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56, 60, 64, 68, 72, 73 (19 values), each with 4 significant figures, in this order, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `43.6652,38.6887,31.704,22.4451,18.8629,17.4125,14.2229,9.51213,8.05179,6.42219,5.12451,3.89216,2.96832,2.54462,1.74074,1.12599,0.873702,0.705272,0.701841` (`list (rel_tol=0.002)`)

#### 10. `ladder_v3_rung_2/projectile_motion` — Projectile motion

**Domain:** `projectile_motion` · **Source:** own generator (answer computed by code) · **Generator:** `r2_projectiles` (`number of cases K=21`, seed `100`) · **Selection:** mean 18347 tok, CV 0.057, correct 5/5

```text
Projectile motion near the Earth's surface (g = 9.8 m/s², no air resistance). In each of the following 21 independent situations find the requested quantity:
1. a ball is launched from a height of 10.8 m above level ground at 59.6 m/s, 65° above the horizontal; horizontal distance from the launch point to the landing point in m.
2. a ball is launched from a height of 28.5 m above level ground at 30.1 m/s, 63° above the horizontal; horizontal distance from the launch point to the landing point in m.
3. a ball is launched from a height of 67.7 m above level ground at 38.5 m/s, 11° below the horizontal; horizontal distance from the launch point to the landing point in m.
4. a ball is launched from a height of 69.6 m above level ground at 40.8 m/s, 53° above the horizontal; speed just before hitting the ground in m/s.
5. a ball is launched from a height of 79.4 m above level ground at 34.7 m/s, 43° above the horizontal; greatest height above the ground reached in m.
6. a ball is launched from a height of 79.5 m above level ground at 8.9 m/s, 74° above the horizontal; speed just before hitting the ground in m/s.
7. a ball is launched from a height of 51.0 m above level ground at 30.0 m/s, 33° below the horizontal; horizontal distance from the launch point to the landing point in m.
8. a ball is launched from a height of 26.4 m above level ground at 22.2 m/s, 72° above the horizontal; speed just before hitting the ground in m/s.
9. a ball is launched from a height of 24.9 m above level ground at 49.8 m/s, 20° above the horizontal; greatest height above the ground reached in m.
10. a ball is launched from a height of 22.5 m above level ground at 44.6 m/s, 75° above the horizontal; speed just before hitting the ground in m/s.
11. a ball is launched from a height of 75.2 m above level ground at 46.4 m/s, 60° above the horizontal; greatest height above the ground reached in m.
12. a ball is launched from a height of 80.2 m above level ground at 33.9 m/s, 58° above the horizontal; greatest height above the ground reached in m.
13. a ball is launched from a height of 22.3 m above level ground at 55.1 m/s, 58° above the horizontal; horizontal distance from the launch point to the landing point in m.
14. a ball is launched from a height of 14.6 m above level ground at 12.3 m/s, 38° above the horizontal; horizontal distance from the launch point to the landing point in m.
15. a ball is launched from a height of 64.6 m above level ground at 56.9 m/s, 67° above the horizontal; greatest height above the ground reached in m.
16. a ball is launched from a height of 6.1 m above level ground at 19.4 m/s, 17° below the horizontal; speed just before hitting the ground in m/s.
17. a ball is launched from a height of 25.6 m above level ground at 3.7 m/s, 9° below the horizontal; speed just before hitting the ground in m/s.
18. a ball is launched from a height of 29.0 m above level ground at 44.3 m/s, 15° below the horizontal; horizontal distance from the launch point to the landing point in m.
19. a ball is launched from a height of 78.0 m above level ground at 8.7 m/s, 48° above the horizontal; horizontal distance from the launch point to the landing point in m.
20. a ball is launched from a height of 23.2 m above level ground at 33.2 m/s, 37° below the horizontal; speed just before hitting the ground in m/s.
21. a ball is launched from a height of 39.4 m above level ground at 28.1 m/s, 71° above the horizontal; horizontal distance from the launch point to the landing point in m.

Give the 21 requested values, each with 4 significant figures, in the order listed, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `282.612,87.2429,114.975,55.0345,107.974,40.4649,49.4209,31.7849,39.7015,49.2967,157.584,122.368,291.743,25.8202,204.565,22.2693,22.7035,65.4486,27.3822,39.4583,60.6934` (`list (rel_tol=0.002)`)

</details>

### Rung 3 — Single field: linear algebra (`bench/ladder/set_v3/rung_3.jsonl`)

| # | ID | Domain | Title | Source | Check | Reference Answer |
|---:|---|---|---|---|---|---|
| 1 | `ladder_v3_rung_3/adjugate` | `adjugate` | Adjugate matrix | own generator (answer computed by code) | `list (rel_tol=0)` | `93, 3, -24, 15, -21, 24, 6, -36, -90, 36, 12, -3, -6, -3,...` |
| 2 | `ladder_v3_rung_3/cholesky` | `cholesky` | Cholesky decomposition | own generator (answer computed by code) | `list (rel_tol=0)` | `1, -1, 2, -2, -2, 3, -1, 1, 2, 1, -1, 2, 1, 1, 2, 0, -2, ...` |
| 3 | `ladder_v3_rung_3/gram_schmidt` | `gram_schmidt` | Gram–Schmidt orthogonalisation | own generator (answer computed by code) | `list (rel_tol=0)` | `4, 4, 15/4, 41/15, 12/41, 7/12, 2/7` |
| 4 | `ladder_v3_rung_3/inverse` | `inverse` | Matrix inverse | own generator (answer computed by code) | `list (rel_tol=0)` | `9, 4, -12, 9, 9, 2, 4, 2, 2, 10, 6, -11, 8, 10, 2, 3, 2, ...` |
| 5 | `ladder_v3_rung_3/leading_minors` | `leading_minors` | Leading principal minors of a symmetric matrix | own generator (answer computed by code) | `list (rel_tol=0)` | `31,912,12641,140312,2333344,18462928,110636584` |
| 6 | `ladder_v3_rung_3/matrix_norms` | `matrix_norms` | Matrix norms | own generator (answer computed by code) | `list (rel_tol=0.002)` | `48,54.626,64,49,70.852,67.3944,37.4833,75,93,52,47,66,82,...` |
| 7 | `ladder_v3_rung_3/minimal_polynomial` | `minimal_polynomial` | Minimal polynomial | own generator (answer computed by code) | `list (rel_tol=0)` | `1, -15, 90, -270, 405, -243` |
| 8 | `ladder_v3_rung_3/plu_pivoting` | `plu_pivoting` | LU decomposition with partial pivoting | own generator (answer computed by code) | `list (rel_tol=0)` | `5, 7, 6, 9, 8, 1, 4, 3, 2, -6, 4, 6, -6, 6, 4, 2, 2, 4` |
| 9 | `ladder_v3_rung_3/smith_form` | `smith_form` | Smith normal form | own generator (answer computed by code) | `list (rel_tol=0)` | `1, 1, 1, 2, 2, 2, 0` |
| 10 | `ladder_v3_rung_3/vector_algebra` | `vector_algebra` | Vector algebra in R³ | own generator (answer computed by code) | `list (rel_tol=0.002)` | `8.5105,52.1201,30.5205,5.09169,2.54,19.564,11.3154,0.9977...` |

<details>
<summary>Full problem statements (10 tasks)</summary>

#### 1. `ladder_v3_rung_3/adjugate` — Adjugate matrix

**Domain:** `adjugate` · **Source:** own generator (answer computed by code) · **Generator:** `r3_adjugate` (`matrix size n=7`, seed `100`) · **Selection:** mean 14507 tok, CV 0.146, correct 5/5

```text
Consider the following 7×7 integer matrix A.

A =
[ -1   0   2  -1   1   1  -1 ]
[  0  -1   0   2   2  -1  -2 ]
[ -2  -2   3   1   8  -2  -5 ]
[  2  -2  -2   7  -2   1  -6 ]
[ -2  -1   4  -2   3   3  -7 ]
[ -1  -2   0   0   9  -5  -4 ]
[  0   2   0  -6  -5   5   3 ]

Compute the adjugate (classical adjoint) adj(A), the transpose of the cofactor matrix, so that A·adj(A) = det(A)·I. Give all 49 entries of adj(A) row by row (first row left to right, then the second row, and so on) as one comma-separated list of integers.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `93, 3, -24, 15, -21, 24, 6, -36, -90, 36, 12, -3, -6, -3, 47, 16, -17, 4, -8, 11, 2, -16, -17, 10, 1, 1, -4, -1, 1, -22, 8, 5, -4, 1, 1, -8, -13, 8, 2, -1, -2, 1, 7, 11, -4, -1, -1, 1, 1` (`list (rel_tol=0)`)

#### 2. `ladder_v3_rung_3/cholesky` — Cholesky decomposition

**Domain:** `cholesky` · **Source:** own generator (answer computed by code) · **Generator:** `r3_cholesky` (`matrix size n=13`, seed `100`) · **Selection:** mean 13924 tok, CV 0.032, correct 5/5

```text
Consider the following symmetric positive definite 13×13 integer matrix A.

A =
[   1   -1   -2   -1   -1    0   -2    1   -1   -2    1    0    0 ]
[  -1    5   -2    3    5   -4    6    1    1    4   -1   -2   -4 ]
[  -2   -2   17    6    1   -2    6   -7    8    2   -2   -4    4 ]
[  -1    3    6    7    6   -7    8   -2    5    3   -2   -5   -4 ]
[  -1    5    1    6   11   -9   10   -4    1    4   -6    0   -4 ]
[   0   -4   -2   -7   -9   11   -9    1   -3   -4    3    6    3 ]
[  -2    6    6    8   10   -9   22  -10    2    6   -7   -7   -9 ]
[   1    1   -7   -2   -4    1  -10   13   -1   -1    7   -3    3 ]
[  -1    1    8    5    1   -3    2   -1   12    7    2   -7   -1 ]
[  -2    4    2    3    4   -4    6   -1    7   18   -6  -11    4 ]
[   1   -1   -2   -2   -6    3   -7    7    2   -6   15    1   -4 ]
[   0   -2   -4   -5    0    6   -7   -3   -7  -11    1   23   -3 ]
[   0   -4    4   -4   -4    3   -9    3   -1    4   -4   -3   25 ]

Compute its Cholesky decomposition A = L·Lᵀ, where L is lower-triangular with positive diagonal entries (all entries of L are integers). Give the entries of L on and below the diagonal row by row (L11; L21, L22; L31, L32, L33; …) as one comma-separated list of integers.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `1, -1, 2, -2, -2, 3, -1, 1, 2, 1, -1, 2, 1, 1, 2, 0, -2, -2, -1, -1, 1, -2, 2, 2, 0, 1, 0, 3, 1, 1, -1, 0, -2, -1, -2, 1, -1, 0, 2, 0, -1, 0, -1, -2, 1, -2, 1, 0, 0, 0, -2, 0, -2, 1, 2, 1, 0, 0, -1, -2, 0, -1, 0, 0, -2, 2, 0, -1, -2, 0, 2, 2, -1, 0, -2, -2, 0, 1, 0, -2, 0, -2, 1, -2, -2, 1, 0, 2, -1, -1, 1` (`list (rel_tol=0)`)

#### 3. `ladder_v3_rung_3/gram_schmidt` — Gram–Schmidt orthogonalisation

**Domain:** `gram_schmidt` · **Source:** own generator (answer computed by code) · **Generator:** `r3_gram_schmidt` (`number of vectors k (in R^(k+1))=7`, seed `100`) · **Selection:** mean 14847 tok, CV 0.066, correct 5/5

```text
Apply the Gram–Schmidt process (standard dot product, no normalisation) to the following 7 vectors of R^8, in the given order:

v1 = (0, 0, 0, 1, 1, 0, 1, -1)
v2 = (0, 1, 0, -1, -1, 1, 0, 2)
v3 = (1, -1, 1, 0, -1, -1, -2, 1)
v4 = (-1, 1, -1, -3, -1, -1, -1, 1)
v5 = (0, 3, 0, -1, 0, 0, 1, 3)
v6 = (-1, 1, -2, -1, 1, 0, 1, -1)
v7 = (-1, -1, -3, -1, 1, -1, 0, -4)

That is, u1 = v1 and u_j = v_j − Σ_{i<j} (v_j·u_i)/(u_i·u_i) u_i. Give the squared lengths u1·u1, …, u7·u7 (in this order) as one comma-separated list of exact numbers (integers or exact fractions a/b where needed).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `4, 4, 15/4, 41/15, 12/41, 7/12, 2/7` (`list (rel_tol=0)`)

#### 4. `ladder_v3_rung_3/inverse` — Matrix inverse

**Domain:** `inverse` · **Source:** own generator (answer computed by code) · **Generator:** `r3_inverse` (`matrix size n=9`, seed `100`) · **Selection:** mean 21863 tok, CV 0.064, correct 5/5

```text
Consider the following 9×9 integer matrix A (its determinant is ±1, so A⁻¹ has integer entries).

A =
[  1   0   0   0  -1   1  -1  -1  -1 ]
[ -1   1  -1   0   0  -2   2   1   1 ]
[  0  -1   2   0   0   2  -2  -1  -1 ]
[  1  -1   2   1  -2   4  -3  -1  -3 ]
[ -1  -1   2  -1   3   1   0  -2   2 ]
[  0   0  -1   0   1   0   1   0   2 ]
[ -1   0  -1  -1   2  -5   2   3   2 ]
[ -1   1   0   1  -3   0  -1   0  -2 ]
[  1   0  -1   1  -2  -1  -2   4  -3 ]

Compute the inverse matrix A⁻¹. Give all 81 entries of A⁻¹ row by row (first row left to right, then the second row, and so on) as one comma-separated list of integers.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `9, 4, -12, 9, 9, 2, 4, 2, 2, 10, 6, -11, 8, 10, 2, 3, 2, 3, 9, 5, -11, 9, 9, 2, 4, 2, 2, 12, 3, -24, 16, 16, 3, 7, 5, 3, 2, 0, -6, 3, 4, 0, 1, 1, 1, -5, -1, 9, -6, -6, -1, -3, -2, -1, -3, -1, 3, -2, -3, -1, -1, -1, -1, -1, 1, 4, -2, -2, 0, -1, -1, 0, 5, 3, -4, 4, 4, 2, 2, 1, 1` (`list (rel_tol=0)`)

#### 5. `ladder_v3_rung_3/leading_minors` — Leading principal minors of a symmetric matrix

**Domain:** `leading_minors` · **Source:** own generator (answer computed by code) · **Generator:** `r3_minors` (`matrix size n=7`, seed `100`) · **Selection:** mean 24046 tok, CV 0.167, correct 5/5

```text
For the symmetric 7×7 integer matrix

[  31    7  -10   19   11   -1   -7 ]
[   7   31    7    7    4   20   10 ]
[ -10    7   20   -5   -5    6   10 ]
[  19    7   -5   23    8    2   -5 ]
[  11    4   -5    8   21    8  -12 ]
[  -1   20    6    2    8   25    3 ]
[  -7   10   10   -5  -12    3   19 ]

find all 7 leading principal minors Δ1, …, Δ7 (Δk is the determinant of the upper-left k×k submatrix). Give the 7 exact integers in the order Δ1, …, Δ7, separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `31,912,12641,140312,2333344,18462928,110636584` (`list (rel_tol=0)`)

#### 6. `ladder_v3_rung_3/matrix_norms` — Matrix norms

**Domain:** `matrix_norms` · **Source:** own generator (answer computed by code) · **Generator:** `r3_norms` (`number of matrices K=50`, seed `100`) · **Selection:** mean 19315 tok, CV 0.069, correct 5/5

```text
Matrix norms. For each of the following 50 integer matrices find the requested norm:

1. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[ -17  -10  -15   11 ]
[  -8    4   14  -12 ]
[   9  -14   -9  -13 ]
[   8    3   10   -8 ]

2. the Frobenius norm ‖A‖_F of
[   7    5    7   14 ]
[  -8  -19   20    8 ]
[  17   18  -13  -12 ]
[ -12   16  -15  -15 ]

3. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[  -3    3  -20  -14  -12   -8 ]
[   7   13   -7  -11   -7  -12 ]
[   6   11   18    5    7   18 ]
[  17   -9   12   20   12   -2 ]
[ -12   -1   -1    6  -11   -2 ]
[   9   20    2   -8   10   -2 ]

4. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[  -9    3   19   10 ]
[   0    3   -8   11 ]
[  -8    5   -6   20 ]
[   6   -2  -15    8 ]

5. the Frobenius norm ‖A‖_F of
[ -19  -17    8  -10  -12   -9 ]
[   2    0    5  -20   11    5 ]
[   5   10    6    2   -1   20 ]
[ -13   11  -13   18   13    6 ]
[  13   17   -8  -18   15   -9 ]
[ -11  -18   -7   13   -6    1 ]

6. the Frobenius norm ‖A‖_F of
[  -6   19  -10    0   -7 ]
[ -16   20   15   14   -9 ]
[  12  -14   -7   20    8 ]
[  19   -3   13   -5  -12 ]
[ -17   18  -14  -18  -12 ]

7. the Frobenius norm ‖A‖_F of
[  -2   -9   -2   15 ]
[   4   -3   14    7 ]
[   9  -11   11   -2 ]
[  18    0    7  -11 ]

8. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[ -18   10   14   -3  -17   17 ]
[  12   -8   -4   -4   16  -19 ]
[  -5    1    4  -19   10    4 ]
[  18    2  -10   14    7    3 ]
[ -14  -16   -1  -19   -2    5 ]
[   7    4   14  -16  -14   14 ]

9. the ∞-norm ‖A‖∞ (maximum absolute row sum) of
[ -14  -16   16   -3   -1    5 ]
[  -6  -20  -17   12   19   19 ]
[  -8   16  -14    0   -9  -10 ]
[  -9   -5   13   18  -17   -5 ]
[ -10   -9   -8   14   15   14 ]
[   8    2    4  -12  -11   12 ]

10. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[   1   13  -19    1 ]
[  -7   -3  -17   -9 ]
[  18  -10   -4    6 ]
[   1   -3  -12   17 ]

11. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[ -11   -6    3  -17 ]
[  18   -7  -20   -9 ]
[ -12   -7   -7   16 ]
[  -3   -9   -6   -5 ]

12. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[   9  -14  -10   -3   19 ]
[  12   -3   12   18   -1 ]
[   1  -13   14   10   -8 ]
[  -8  -16   -1   16   14 ]
[  -3   20    8   -3  -13 ]

13. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[  -4   10    1   -7   -8    5 ]
[ -10  -10   -9  -13   14   10 ]
[ -18  -11   -1    9  -20   19 ]
[  -4   12   12   11    2   14 ]
[   9   -1   -9  -14  -18  -10 ]
[ -14    8   11   -8   20  -10 ]

14. the Frobenius norm ‖A‖_F of
[ -19   11   -5  -15   14   16 ]
[ -10  -17  -20  -10    6  -17 ]
[ -16  -15    1    4    0   13 ]
[  18  -18   17    2  -17   -7 ]
[   9   -3  -16   -7  -11    9 ]
[   4   14    0   12  -13   20 ]

15. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[  -1    9    0    1   -8   -2 ]
[ -10    7  -10   -7    3   13 ]
[   7   12  -20    9    7   19 ]
[  16   -2   11  -20  -16   -2 ]
[ -20  -19  -20   17  -16   -1 ]
[  -5  -16  -16   -8   -9    5 ]

16. the Frobenius norm ‖A‖_F of
[ -10  -12    8   20  -19 ]
[ -17    4   -6  -18  -19 ]
[  -7    5   -1   -2   12 ]
[  12   -4  -17    5   15 ]
[  19   -3   19    9   12 ]

17. the Frobenius norm ‖A‖_F of
[  15   13  -18   -9   20 ]
[   9  -20   -3   -7    6 ]
[  -4   10    1   14   17 ]
[ -16   18  -11   13   13 ]
[ -10    4   -3  -17  -10 ]

18. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[  18    0   18  -18  -19    4 ]
[  13  -20  -10   16   -7   -5 ]
[  -5   -2   -8   12   -7   -7 ]
[  17    2    4    5    8    7 ]
[  -4    5  -11    6   -3    5 ]
[  11   -5   18   -1   10    3 ]

19. the Frobenius norm ‖A‖_F of
[   9  -16    0    8  -19 ]
[ -18   16   -3   11   16 ]
[  -5   10   -5  -13  -19 ]
[ -16    9  -17   -5  -16 ]
[  13  -13   -2    5  -14 ]

20. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[  10  -11   11   14    5    9 ]
[   9  -13    5   -9   -9   -1 ]
[  12   17   11  -18  -17    4 ]
[  -6    0   -8    4    1    6 ]
[  -4   -8  -18    8   10    8 ]
[ -19  -14    1    1   13   17 ]

21. the ∞-norm ‖A‖∞ (maximum absolute row sum) of
[  18   18   -3    4    3 ]
[  18    8   11   -6   13 ]
[ -19  -17  -14    9   -1 ]
[ -18   -3   14    6   -1 ]
[   1  -20   12  -19   11 ]

22. the Frobenius norm ‖A‖_F of
[  16    6    3   15   -7 ]
[ -15   20   -5    3  -13 ]
[  -1   11    8  -10   -3 ]
[  17   18  -16   -9  -17 ]
[  11   15   20    3  -11 ]

23. the Frobenius norm ‖A‖_F of
[  16  -17   18  -13    0    5 ]
[   7   -1  -13  -14  -13    4 ]
[  -8    6   15   18  -13   11 ]
[  -1   -7  -20   14   16    5 ]
[   4   -2   13   -1  -14  -20 ]
[   7  -17  -16   18    7  -19 ]

24. the Frobenius norm ‖A‖_F of
[   6   12    7  -18 ]
[  -5  -16  -13    0 ]
[  -4   16  -15   -4 ]
[  -5    3  -16   20 ]

25. the Frobenius norm ‖A‖_F of
[  -9   -3    7   -1 ]
[  18   12  -16   15 ]
[ -14   12   -3   13 ]
[ -12    3    3   13 ]

26. the ∞-norm ‖A‖∞ (maximum absolute row sum) of
[ -17    2    8   10 ]
[   8   -8   20    2 ]
[ -16    1  -15   12 ]
[ -18   -9   17   -6 ]

27. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[  17  -14    0   16   -4 ]
[  17    8    0   -4  -18 ]
[  12  -14  -20   -1  -16 ]
[   2   -9   -2   18   14 ]
[  13   18   -1  -17  -20 ]

28. the Frobenius norm ‖A‖_F of
[   4   12   19   -7   15   -3 ]
[  12   -6   19   16   13   -1 ]
[  15    5   -7    2    0    6 ]
[  -4    6   -3    9  -16    4 ]
[  -5    0   -9  -12    0    7 ]
[  -4  -17   -7  -17    1  -12 ]

29. the ∞-norm ‖A‖∞ (maximum absolute row sum) of
[   4    4  -10  -10 ]
[  -8   18  -12   12 ]
[   0   18   10   -4 ]
[ -11   18   -2   17 ]

30. the ∞-norm ‖A‖∞ (maximum absolute row sum) of
[  -9  -10    9   16 ]
[   9   -8   -3    1 ]
[ -13   16    5    0 ]
[  -2    0   19    7 ]

31. the Frobenius norm ‖A‖_F of
[  -6    1    0  -17   13    8 ]
[  -7  -10   17  -17   20    0 ]
[  17   -5   14    0  -10   14 ]
[  12  -14  -11  -16  -17   16 ]
[   5  -20   -2   -9   10   -6 ]
[   5  -20   14   -2   -2  -16 ]

32. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[   3  -14   11    5    5  -12 ]
[ -14   14    7   18   15   14 ]
[  14   -5  -20   10    8  -13 ]
[ -20   -7   -1   -5   -3   11 ]
[ -11   -3  -12  -16   19  -14 ]
[ -17    1  -11   16   20   -7 ]

33. the Frobenius norm ‖A‖_F of
[   0   15    1   -5 ]
[  -2   -5   -2  -20 ]
[  -3   20    2  -16 ]
[ -13    2  -17  -12 ]

34. the ∞-norm ‖A‖∞ (maximum absolute row sum) of
[  -9   -1   17    5    5 ]
[ -12  -10    8  -17   -2 ]
[  -6   -6   12  -11    2 ]
[   7  -16  -19   10  -19 ]
[ -17    8   20   -8  -18 ]

35. the Frobenius norm ‖A‖_F of
[   2   19  -12   -1  -12 ]
[   8  -11    7  -17   20 ]
[ -16  -13  -10   16    9 ]
[ -17    4    2    7   -9 ]
[ -13  -14   -5   17   -7 ]

36. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[  -4   -6   17    8    5    2 ]
[  15  -14  -14   -1   -5  -17 ]
[  -6   -9   10  -15  -16    5 ]
[  12   17   20   13   18  -14 ]
[  -5    0   17   18   -3   -7 ]
[  10   -5  -13    3   15  -11 ]

37. the ∞-norm ‖A‖∞ (maximum absolute row sum) of
[  12   -5   -5  -13   -7   14 ]
[  -2   16    5   -3   -3   -5 ]
[  -4   -4   -2  -14   -7  -14 ]
[  14   18  -17   14   20  -20 ]
[  17    1   14   -7  -20   10 ]
[ -15  -10   10   -5   14   14 ]

38. the Frobenius norm ‖A‖_F of
[  12  -20    8  -19   15  -13 ]
[  -6  -11   -3    6   19   16 ]
[  11    2   15   13   -1   11 ]
[   7   10    0  -18   -1  -13 ]
[   2   19  -13   10  -11   12 ]
[  12  -14  -15   -1   -1    4 ]

39. the ∞-norm ‖A‖∞ (maximum absolute row sum) of
[   3   11    5   -8   -9    4 ]
[ -20   -1    4   14   14   -6 ]
[  -3   17    1    7    0  -16 ]
[  -1  -20   -9  -13   -9   -4 ]
[  -9   -9   -7   14  -18  -17 ]
[  -8    1   -7   18  -16  -19 ]

40. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[  18  -18  -13   -2   19   -1 ]
[   5    5   -2    9  -20   11 ]
[   4    9   -8  -16   10   18 ]
[ -12    1   13    7    3   -1 ]
[ -13  -12   -2   -6   -5   -2 ]
[ -16   -3   13   -8    7    9 ]

41. the ∞-norm ‖A‖∞ (maximum absolute row sum) of
[  -7    4    4  -14   18 ]
[ -18  -13    0    5  -19 ]
[ -17  -15  -20   20   16 ]
[  11   14   -3   -4   19 ]
[   2   -3  -14   -8  -10 ]

42. the Frobenius norm ‖A‖_F of
[   0    5  -12    7   -4   10 ]
[  -9   11   13    0  -17   15 ]
[ -14   16   10    2    8   -7 ]
[  -1    7   -4   -8  -15   -3 ]
[ -19   17    8  -11    5    2 ]
[  11  -15   15   11   -3   -1 ]

43. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[  -8  -16   -8   13   14 ]
[ -12   -1   -4   -7  -11 ]
[   4   -1  -14   -6    2 ]
[   8    5   12   10  -19 ]
[  -6   11   19    7   13 ]

44. the Frobenius norm ‖A‖_F of
[   6   -7    3  -14  -17 ]
[ -18   10  -15   15    7 ]
[   3   -6   16   -6   -7 ]
[   3  -17    1  -10   -1 ]
[  15    1  -15  -15  -17 ]

45. the ∞-norm ‖A‖∞ (maximum absolute row sum) of
[  20   16   18   14 ]
[ -16  -13    8  -18 ]
[  10    8   -4   11 ]
[ -18    1   -5  -13 ]

46. the ∞-norm ‖A‖∞ (maximum absolute row sum) of
[   6  -11   13  -14   12 ]
[  17   19   16  -13    9 ]
[  14   -8   12    3  -11 ]
[ -16    4   15   -3    1 ]
[  11  -13  -20  -14  -20 ]

47. the Frobenius norm ‖A‖_F of
[  -2  -17   -2  -16 ]
[ -18  -13   16   18 ]
[   8   16  -17   16 ]
[  -4   15    9    3 ]

48. the 1-norm ‖A‖₁ (maximum absolute column sum) of
[  -2  -18   -7   10   20 ]
[  13   -5    0   -5   -9 ]
[  -6    9   12  -14   -8 ]
[   5   14    2   16   18 ]
[  17    3  -19   -1   13 ]

49. the ∞-norm ‖A‖∞ (maximum absolute row sum) of
[   9   19    3   11 ]
[  12   18    8   14 ]
[  13   -2    8  -19 ]
[  12    8  -19    9 ]

50. the ∞-norm ‖A‖∞ (maximum absolute row sum) of
[   0    2    4   -8 ]
[  -8   11   20  -10 ]
[  -2    7   19  -12 ]
[   1   13    9  -12 ]

Give the 50 values, each with 4 significant figures (integers may be given exactly), in the order listed, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `48,54.626,64,49,70.852,67.3944,37.4833,75,93,52,47,66,82,76.5898,77,63.0317,62.6817,69,62.2736,63,63,61.7495,75.1199,46.9681,44.0227,50,72,60.0916,50,44,72.698,79,44.2606,71,60.05,91,103,70.342,74,68,88,61.79,59,57.0351,68,78,53.1225,68,52,49` (`list (rel_tol=0.002)`)

#### 7. `ladder_v3_rung_3/minimal_polynomial` — Minimal polynomial

**Domain:** `minimal_polynomial` · **Source:** own generator (answer computed by code) · **Generator:** `r3_minpoly` (`matrix size n=7`, seed `100`) · **Selection:** mean 19702 tok, CV 0.227, correct 5/5

```text
Consider the following 7×7 integer matrix A. Its only eigenvalue is 3.

A =
[ -1   5  -6  -2   2  -2  -1 ]
[  4  -3   8   2  -5   4   1 ]
[  3  -6   9   2  -4   3   0 ]
[  5  -6   9   5  -5   4   2 ]
[  2  -1   2   1   4   0   1 ]
[  5  -2   6   2   1   4   3 ]
[ -1   3  -3  -1   3  -2   3 ]

Find the minimal polynomial m(x) of A: the monic polynomial of least degree with m(A) = 0. Give its coefficients from the highest degree down to the constant term (starting with the leading 1 and including zero coefficients) as one comma-separated list of integers.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `1, -15, 90, -270, 405, -243` (`list (rel_tol=0)`)

#### 8. `ladder_v3_rung_3/plu_pivoting` — LU decomposition with partial pivoting

**Domain:** `plu_pivoting` · **Source:** own generator (answer computed by code) · **Generator:** `r3_plu` (`matrix size n=9`, seed `100`) · **Selection:** mean 12767 tok, CV 0.092, correct 5/5

```text
Consider the following 9×9 integer matrix A.

A =
[  0   0   0  -3   0   6   4  -2  -5 ]
[  3  -3  -6   3   6   1   3  -4  -1 ]
[ -3   5   2  -5   2  -1  -5   6   2 ]
[  0  -2  -2   3  -2   0   1  -2   1 ]
[ -6   6   6  -2   0  -2  -4   0   4 ]
[  3  -3   3  -3  -6   1   2  -2  -4 ]
[ -3   7   7  -7   4  -1   0   0  -4 ]
[ -3   3   3   2   9  -3   0  -9   2 ]
[  0   2   2  -9  -4   4  -3   6  -7 ]

Perform Gaussian elimination with partial pivoting to obtain PA = LU (P a permutation matrix, L unit lower-triangular, U upper-triangular). Pivot rule: at step k (k = 1, …, n), among the rows in positions k, …, n of the current matrix choose the one whose entry in column k has the largest absolute value (if several tie, the one in the smallest position) and swap it into position k; then eliminate the entries below the pivot. Let r_1, …, r_n be the original row numbers (1-based row indices in A) of the rows that end up in positions 1, …, n, i.e. row k of PA is row r_k of A. Give r_1, …, r_n followed by the diagonal entries U11, …, Unn of U, as one comma-separated list (2n numbers; the diagonal entries are integers).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `5, 7, 6, 9, 8, 1, 4, 3, 2, -6, 4, 6, -6, 6, 4, 2, 2, 4` (`list (rel_tol=0)`)

#### 9. `ladder_v3_rung_3/smith_form` — Smith normal form

**Domain:** `smith_form` · **Source:** own generator (answer computed by code) · **Generator:** `r3_smith` (`matrix size n=7`, seed `100`) · **Selection:** mean 14882 tok, CV 0.251, correct 5/5

```text
Consider the following 7×7 integer matrix A.

A =
[ -1   1   0  -2  -2  -2   1 ]
[  0  -2   1   5   2   2   3 ]
[ -3   0   5  -5  -5  -1   3 ]
[ -1   2  -1  -5  -3  -3  -3 ]
[  0  -4   1  11   4   2   3 ]
[ -3   0   5  -3  -5  -1   7 ]
[ -5   0   9  -9  -9  -1   5 ]

Compute the Smith normal form of A over the integers: the diagonal matrix diag(d_1, …, d_n) obtained from A by invertible integer row and column operations, with d_i ≥ 0 and d_i dividing d_(i+1) for every i (zeros, if any, come last). Give the invariant factors d_1, …, d_7 as one comma-separated list of non-negative integers.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `1, 1, 1, 2, 2, 2, 0` (`list (rel_tol=0)`)

#### 10. `ladder_v3_rung_3/vector_algebra` — Vector algebra in R³

**Domain:** `vector_algebra` · **Source:** own generator (answer computed by code) · **Generator:** `r3_vectors` (`number of cases K=30`, seed `100`) · **Selection:** mean 16957 tok, CV 0.053, correct 5/5

```text
Vector algebra in R³ (standard Euclidean coordinates). Find the requested quantity in each of the following 30 independent situations:
1. P1 = (1, 0, -9), P2 = (2, 7, 5), P3 = (7, 3, -3); the distance from P1 to the line through P2 and P3.
2. P1 = (5, 4, -1), P2 = (4, 4, -8), P3 = (-9, 5, 5); the area of the triangle with vertices P1, P2, P3.
3. P1 = (3, -7, 5), P2 = (-5, -4, -2), P3 = (-8, 2, -2); the area of the triangle with vertices P1, P2, P3.
4. P1 = (0, 7, 0), P2 = (1, -6, -5), P3 = (-9, 7, 6), P4 = (0, -9, -1); the distance from P1 to the plane through P2, P3, P4.
5. P1 = (7, 0, -6), P2 = (5, -2, -8), P3 = (-1, 7, 1), P4 = (-6, -8, 4); the distance from P1 to the plane through P2, P3, P4.
6. P1 = (-2, 3, -7), P2 = (-5, 7, -2), P3 = (-8, 8, 8); the area of the triangle with vertices P1, P2, P3.
7. P1 = (-1, 2, 8), P2 = (0, 0, -6), P3 = (-1, -5, -1); the distance from P1 to the line through P2 and P3.
8. P1 = (3, 4, 4), P2 = (4, 8, 7), P3 = (3, -5, 0); the distance from P1 to the line through P2 and P3.
9. P1 = (3, -9, 1), P2 = (9, 9, 8), P3 = (-5, 1, -8); the area of the triangle with vertices P1, P2, P3.
10. P1 = (5, -4, -4), P2 = (8, 4, 0), P3 = (5, 4, 0); the distance from P1 to the line through P2 and P3.
11. P1 = (5, 0, -7), P2 = (-2, -4, -1), P3 = (-9, 7, -5), P4 = (9, -4, 7); the volume of the tetrahedron with vertices P1, P2, P3, P4.
12. P1 = (7, -6, 1), P2 = (-5, 9, -2), P3 = (7, -7, -8), P4 = (0, -2, 8); the distance from P1 to the plane through P2, P3, P4.
13. P1 = (-1, 6, 2), P2 = (5, 5, -1), P3 = (5, -3, 4); the distance from P1 to the line through P2 and P3.
14. P1 = (2, -9, 0), P2 = (5, 0, -6), P3 = (6, 8, -5), P4 = (-6, -8, 2); the distance from P1 to the plane through P2, P3, P4.
15. P1 = (-9, -8, -7), P2 = (1, -4, 0), P3 = (-6, 2, -6), P4 = (-8, -5, -3); the distance from P1 to the plane through P2, P3, P4.
16. P1 = (0, 1, -2), P2 = (7, 2, 7), P3 = (-5, -8, -8), P4 = (-6, 2, 2); the distance from P1 to the plane through P2, P3, P4.
17. P1 = (0, 0, -8), P2 = (1, -2, -5), P3 = (4, 7, -3); the distance from P1 to the line through P2 and P3.
18. P1 = (5, 2, -9), P2 = (0, 0, 4), P3 = (5, 4, -8), P4 = (-7, -1, -6); the volume of the tetrahedron with vertices P1, P2, P3, P4.
19. P1 = (6, -7, 8), P2 = (-8, 9, -1), P3 = (7, -7, -7); the area of the triangle with vertices P1, P2, P3.
20. P1 = (-7, -8, -4), P2 = (7, 1, 1), P3 = (0, 5, -4); the distance from P1 to the line through P2 and P3.
21. P1 = (-4, -2, -3), P2 = (4, 0, 4), P3 = (-3, -3, -7), P4 = (-7, -7, -6); the distance from P1 to the plane through P2, P3, P4.
22. P1 = (7, 7, -8), P2 = (4, 8, -1), P3 = (9, -2, 6), P4 = (9, -2, 5); the distance between the line through P1, P2 and the line through P3, P4.
23. P1 = (-2, -8, 3), P2 = (6, -8, 9), P3 = (0, 9, -4); the distance from P1 to the line through P2 and P3.
24. P1 = (-5, 4, -6), P2 = (-4, 1, -8), P3 = (1, -1, 5), P4 = (-3, -8, -4); the volume of the tetrahedron with vertices P1, P2, P3, P4.
25. P1 = (2, 9, 2), P2 = (-9, 0, 0), P3 = (-7, 4, 2), P4 = (3, -9, -8); the distance from P1 to the plane through P2, P3, P4.
26. P1 = (-6, -4, 3), P2 = (7, 2, -8), P3 = (7, -9, 9), P4 = (-2, 0, -2); the volume of the tetrahedron with vertices P1, P2, P3, P4.
27. P1 = (8, -4, -5), P2 = (-8, 3, 7), P3 = (-1, 3, 2); the area of the triangle with vertices P1, P2, P3.
28. P1 = (-2, 6, -5), P2 = (-1, -5, 0), P3 = (0, -5, 0); the area of the triangle with vertices P1, P2, P3.
29. P1 = (-4, 9, -6), P2 = (-6, -5, -6), P3 = (3, 6, 5); the distance from P1 to the line through P2 and P3.
30. P1 = (1, -6, -7), P2 = (3, -8, 0), P3 = (-6, -6, 5), P4 = (-8, -2, -8); the volume of the tetrahedron with vertices P1, P2, P3, P4.

Give the 30 values, each with 4 significant figures, in the order listed, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `8.5105,52.1201,30.5205,5.09169,2.54,19.564,11.3154,0.997714,154.47,8.94427,231.667,2.2376,6.74162,3.98012,4.34668,3.53144,3.62468,48.5,162.648,14.7614,2.27605,7.90569,8.23786,36,0.94346,40.8333,30.1745,6.04152,10.4119,10.3333` (`list (rel_tol=0.002)`)

</details>

### Rung 4 — Single template: determinants (`bench/ladder/set_v3/rung_4.jsonl`)

| # | ID | Domain | Title | Source | Check | Reference Answer |
|---:|---|---|---|---|---|---|
| 1 | `ladder_v3_rung_4/determinant_01` | `determinant_01` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-14874` |
| 2 | `ladder_v3_rung_4/determinant_02` | `determinant_02` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-992` |
| 3 | `ladder_v3_rung_4/determinant_03` | `determinant_03` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-12418` |
| 4 | `ladder_v3_rung_4/determinant_04` | `determinant_04` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-23185` |
| 5 | `ladder_v3_rung_4/determinant_05` | `determinant_05` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-7537` |
| 6 | `ladder_v3_rung_4/determinant_06` | `determinant_06` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-14675` |
| 7 | `ladder_v3_rung_4/determinant_07` | `determinant_07` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-13488` |
| 8 | `ladder_v3_rung_4/determinant_08` | `determinant_08` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `4180` |
| 9 | `ladder_v3_rung_4/determinant_09` | `determinant_09` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-17434` |
| 10 | `ladder_v3_rung_4/determinant_10` | `determinant_10` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `23475` |

<details>
<summary>Full problem statements (10 tasks)</summary>

#### 1. `ladder_v3_rung_4/determinant_01` — Determinant of an integer matrix

**Domain:** `determinant_01` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=7`, seed `6000`) · **Selection:** mean 13374 tok, CV 0.18, correct 5/5

```text
Compute the determinant of the following 7×7 integer matrix A.

A =
[ -4   1   3   1  -3   1  -3 ]
[  4   2   0  -1  -3   2   0 ]
[ -2   0  -1   2   2  -3   2 ]
[ -2  -4   3   3  -1   2   2 ]
[ -3   4  -3  -1  -4  -2   1 ]
[ -1  -4   2  -1  -3   3  -4 ]
[  0   2  -1   2   2   0   2 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-14874` (`num (rel_tol=0)`)

#### 2. `ladder_v3_rung_4/determinant_02` — Determinant of an integer matrix

**Domain:** `determinant_02` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=7`, seed `6001`) · **Selection:** mean 14749 tok, CV 0.237, correct 5/5

```text
Compute the determinant of the following 7×7 integer matrix A.

A =
[ -2   3   2  -2  -3   2   0 ]
[ -1  -3   4  -3  -1  -4   3 ]
[  4   1   2   3   3  -3  -2 ]
[ -3   4   1   3  -3   0   2 ]
[ -4   4   2   3  -4   1   2 ]
[ -1   2   1  -1   4  -1   0 ]
[  0  -1  -2  -1  -1   3  -1 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-992` (`num (rel_tol=0)`)

#### 3. `ladder_v3_rung_4/determinant_03` — Determinant of an integer matrix

**Domain:** `determinant_03` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=7`, seed `6003`) · **Selection:** mean 14129 tok, CV 0.231, correct 5/5

```text
Compute the determinant of the following 7×7 integer matrix A.

A =
[  4   0   4   2  -1   0   0 ]
[ -1   4  -4  -4  -4   2  -3 ]
[ -4   1   4   1   3   1   4 ]
[ -2  -4  -2   3  -2  -4  -3 ]
[ -3   3   1  -1   4  -2   2 ]
[  1   0  -1  -1   2   0  -4 ]
[ -2  -3   2   2   1   0   4 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-12418` (`num (rel_tol=0)`)

#### 4. `ladder_v3_rung_4/determinant_04` — Determinant of an integer matrix

**Domain:** `determinant_04` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=7`, seed `6004`) · **Selection:** mean 13922 tok, CV 0.072, correct 5/5

```text
Compute the determinant of the following 7×7 integer matrix A.

A =
[  2   3  -2   4   0  -1   0 ]
[  2   3  -4  -1  -1   1   2 ]
[  0  -2   0   0  -2  -2   3 ]
[  3  -1  -4   2  -4   2   2 ]
[  4   2   1  -4   1  -4   4 ]
[  1   1  -4   4  -2   1   4 ]
[  3   0  -3   1   1  -2   1 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-23185` (`num (rel_tol=0)`)

#### 5. `ladder_v3_rung_4/determinant_05` — Determinant of an integer matrix

**Domain:** `determinant_05` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=7`, seed `6008`) · **Selection:** mean 17480 tok, CV 0.239, correct 5/5

```text
Compute the determinant of the following 7×7 integer matrix A.

A =
[  2  -4   4   2   3   2  -1 ]
[  3   3  -1   2  -2   0   4 ]
[  2  -2   4   4  -4   3   0 ]
[ -4  -2  -1   1   4   0   2 ]
[ -2   1   3   4   1  -4   2 ]
[  1  -3   2   4  -4   4   4 ]
[ -3  -4   0  -3  -4   2   0 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-7537` (`num (rel_tol=0)`)

#### 6. `ladder_v3_rung_4/determinant_06` — Determinant of an integer matrix

**Domain:** `determinant_06` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=7`, seed `6009`) · **Selection:** mean 14982 tok, CV 0.132, correct 5/5

```text
Compute the determinant of the following 7×7 integer matrix A.

A =
[  1  -2  -1  -2   4   4  -3 ]
[ -1   0  -3  -3   3  -1   3 ]
[  2   4   3   3   3   4   4 ]
[ -2   2   1   3   0  -3   4 ]
[ -2   0  -1  -3   2   0   4 ]
[ -4  -2  -1   0   0   1  -3 ]
[  1  -1   4  -4   4  -1   3 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-14675` (`num (rel_tol=0)`)

#### 7. `ladder_v3_rung_4/determinant_07` — Determinant of an integer matrix

**Domain:** `determinant_07` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=7`, seed `6010`) · **Selection:** mean 12532 tok, CV 0.042, correct 5/5

```text
Compute the determinant of the following 7×7 integer matrix A.

A =
[  1  -4  -4  -3   3   3   0 ]
[ -1   0   3  -2   4   2   2 ]
[  0  -3   1  -1   0   3  -2 ]
[  1   3  -1   1  -4   2   2 ]
[ -4  -1   0  -4   4   3  -2 ]
[  3   1  -3   3  -2  -1   4 ]
[ -2   1   2   4  -4  -1   2 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-13488` (`num (rel_tol=0)`)

#### 8. `ladder_v3_rung_4/determinant_08` — Determinant of an integer matrix

**Domain:** `determinant_08` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=7`, seed `6012`) · **Selection:** mean 15497 tok, CV 0.094, correct 5/5

```text
Compute the determinant of the following 7×7 integer matrix A.

A =
[ -3  -1   0   1  -2  -4  -2 ]
[ -3  -4   3   3  -3  -1  -4 ]
[  4  -2   1   3   1   3  -2 ]
[ -2  -2  -1  -2   4  -1  -2 ]
[  2   4   2  -1  -4   3   0 ]
[ -2  -2  -4  -3  -3  -3   1 ]
[  4   2  -3   1  -2  -1   1 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `4180` (`num (rel_tol=0)`)

#### 9. `ladder_v3_rung_4/determinant_09` — Determinant of an integer matrix

**Domain:** `determinant_09` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=7`, seed `6015`) · **Selection:** mean 16855 tok, CV 0.125, correct 5/5

```text
Compute the determinant of the following 7×7 integer matrix A.

A =
[ -4  -4   1  -4  -4   2   4 ]
[ -2   4  -4  -1  -1   2  -2 ]
[  0   4   2   4  -3   1  -1 ]
[ -3   0   3  -2  -4   4   1 ]
[  3  -4   0   4   1  -3  -2 ]
[ -3  -3  -3  -2   1  -1   0 ]
[ -4  -2   4  -2   4   3  -1 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-17434` (`num (rel_tol=0)`)

#### 10. `ladder_v3_rung_4/determinant_10` — Determinant of an integer matrix

**Domain:** `determinant_10` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=7`, seed `6016`) · **Selection:** mean 12324 tok, CV 0.165, correct 5/5

```text
Compute the determinant of the following 7×7 integer matrix A.

A =
[  1   2  -4  -4   3  -2  -2 ]
[ -1  -2  -4  -3   2  -2   3 ]
[  2   3   4  -4   3   2  -4 ]
[  4  -4   0  -4  -3  -1   4 ]
[ -2   3   0   3  -3  -2   3 ]
[  4   4   0   3  -4  -1   4 ]
[  1   4   1  -2  -4  -4   0 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `23475` (`num (rel_tol=0)`)

</details>

## 2. Ladder `set_v2` (including Paper Prelude Tasks)

Second-generation 4-rung ladder (10 distinct topics per rung, 14–23k mean tokens on `DeepSeek-V4-Flash`). Also supplies the prelude problems used in `semantic-detection-paper`: `ladder_v2_rung_1/music`, `ladder_v2_rung_3/basis_coordinates`, and `ladder_v2_rung_4/determinant_01`.

### Rung 1 — Distinct fields (`bench/ladder/set_v2/rung_1.jsonl`)

| # | ID | Domain | Title | Source | Check | Reference Answer |
|---:|---|---|---|---|---|---|
| 1 | `ladder_v2_rung_1/biology` | `biology` | mRNA translation: amino acid counting | own generator (answer computed by code) | `list (rel_tol=0)` | `23,24,45` |
| 2 | `ladder_v2_rung_1/calendar` | `calendar` | Calendar arithmetic: counting days (Reasoning Gym) | Reasoning Gym calendar_arithmetic (count_business_days, count_days; reasoning-gym 0.1.19) (generated; generator seed and year in task data) | `list (rel_tol=0)` | `11,46,28,5,2,1,81,17,17,26,7,20,90,21,20,89,1,1,101,45,1,...` |
| 3 | `ladder_v2_rung_1/chemistry` | `chemistry` | Salt mixture composition from mass loss | own generator (answer computed by code) | `list (rel_tol=0.003)` | `55.0,81.0,33.0,30.1,36.1` |
| 4 | `ladder_v2_rung_1/computer_science` | `computer_science` | Stack machine program execution | own generator (answer computed by code) | `num (rel_tol=0)` | `-84` |
| 5 | `ladder_v2_rung_1/cryptography` | `cryptography` | Diffie-Hellman: shared key via discrete logarithm | own generator (answer computed by code) | `num (rel_tol=0)` | `147` |
| 6 | `ladder_v2_rung_1/economics` | `economics` | Cournot equilibrium with inactive firms | own generator (answer computed by code) | `num (rel_tol=0)` | `5960/43` |
| 7 | `ladder_v2_rung_1/finance` | `finance` | Loan balance with prepayments | own generator (answer computed by code) | `num (rel_tol=0)` | `26960.19` |
| 8 | `ladder_v2_rung_1/genetics` | `genetics` | Selection in a one-locus model | own generator (answer computed by code) | `num (rel_tol=0.001)` | `0.6379` |
| 9 | `ladder_v2_rung_1/linguistics` | `linguistics` | Sorting words by an invented alphabet | own generator (answer computed by code) | `list` | `bozore,bopo,boriru,bipi,bir,bubob,bunou,buzizuo,nuribeb,n...` |
| 10 | `ladder_v2_rung_1/music` | `music` | Just intonation: frequency of the last note *(Prelude for Paper Set 1 (Distinct fields))* | own generator (answer computed by code) | `num (rel_tol=0)` | `563200/2187` |

<details>
<summary>Full problem statements (10 tasks)</summary>

#### 1. `ladder_v2_rung_1/biology` — mRNA translation: amino acid counting

**Domain:** `biology` · **Source:** own generator (answer computed by code) · **Generator:** `r1_bio_translation` (`number of codons=650`, seed `1500`) · **Selection:** mean 20031 tok, CV 0.153, correct 5/5

```text
An mRNA of 650 codons is written below 5'→3', codon by codon (spaces separate the codons). Translation starts at the first codon (AUG, which encodes Met) and proceeds codon by codon until the stop codon at the end; the stop codon adds no amino acid. There are no other stop codons in the sequence.

Standard genetic code (RNA codons):
  Ala: GCU, GCC, GCA, GCG
  Arg: CGU, CGC, CGA, CGG, AGA, AGG
  Asn: AAU, AAC
  Asp: GAU, GAC
  Cys: UGU, UGC
  Gln: CAA, CAG
  Glu: GAA, GAG
  Gly: GGU, GGC, GGA, GGG
  His: CAU, CAC
  Ile: AUU, AUC, AUA
  Leu: UUA, UUG, CUU, CUC, CUA, CUG
  Lys: AAA, AAG
  Met: AUG
  Phe: UUU, UUC
  Pro: CCU, CCC, CCA, CCG
  Ser: UCU, UCC, UCA, UCG, AGU, AGC
  Thr: ACU, ACC, ACA, ACG
  Trp: UGG
  Tyr: UAU, UAC
  Val: GUU, GUC, GUA, GUG
  Stop: UAA, UAG, UGA

mRNA:
AUG AGA GCU GUG CCU UCG CGA UAC UAU CGC UUC CCA UAC CGC GCG CCG AGU ACU CCC GAC UCA UCC ACA GGA GCU CUA UUG CCG CCG AUU GCC GGA UUA ACG UCU ACC GUC GCC GCA GGA AGU CUC GGC AGU GCG CGA CAG GGG ACU GCC GCA CGA CCU GUC GAG CCU ACG GUA CCU GGU UUG CGC GUG GCA UGC CGG CUU AGU AAU GCC GAA GCG CCG AAC GUA CUU AGC CCA UCC AUA CGU AUU CUA CUC CAU ACC CAG UGG AUG AUG GUC AUC ACA UGU UUG GAG GUC CUU UCU CUU ACG UCG GCC AAA GUA GCG CUC AUA AUG GCG ACG GGC CGG GCA CUU ACU AUU GCU AUC CGU CUU GAU UGG UAU AUA GUA UAC GGU AUA UUU CAG GUU UGC GAC GGA AGC ACG AAU AAA ACA CUC ACG CAU UUU GAU UGU CAG ACA GCG CCU UGG GGG AGU UUA AUG GUA CUA UUU AGA UCA ACA CGG CGA AUG GAA GUG UAU AAG CUA CAU AAC AAA AAC GAC GCU GUC CGG GGG UCC AUU GUU UAU CCU UGG AUG UUU CUC ACU GGA UGU CCC UCA GUG GUA UGG CGC UCG GCC AAU AUA CAU CGG GUC CCU ACA AUU GAU CAG AAA UGG UUA GUU UCU UGU GCU UUC UGG CGA CCC AAU AAA AGC CUG CAG CAC CGU UUC ACC CCG ACA AGA AUC UGG AGG GCA GAC ACG UGC UAC CAG GUC GGU CGA UCA ACC CGC GAA CGG GUA UUC GCA CCU GGC GUA UAC GAU GCG UAC CCC GCG GCC GAA ACG ACA CAC CAU AAC UGC GCA GCC GAU GAU UGU GCG CCG UCA AUC GUG CCA GGC AGA AAU AUG GAU UUU GGG AUA CAU AUC ACG UGG GCG GUA AGG AAG AGU GGG CCG CCC GGC CUU UAU CAG UCC GUA GCC CCA GUG CAC UAU UUG CUA AAA UAU CGC GGA UGU UCG CCC AAG GUG CCC AAA GGG ACA UUA CGU AAU AUA UCU UGG CUG CCU CGG UAC CAC GUG AGC CCA GGC CUU UAU UAU AUA CGA AAG ACG CCU GCG UAC AGG UCG AUC CGA CAG CAG CAA CUU AAU UCA UCA GGA AUG ACA UCA UCC GCU AAG CAC GGC GCU AAC UGU CGG AGU GGA UGG GUA CGG AGG CAA GUC AUG GCU UAU GGG GGU CCU GAU GCU GCG AAC GUG ACC ACG UUA CAU GAU GAA UGG GUG CGA UUA GUG GUC AUG AAU CCC GGU GAG UUA UGG AUU GCU AAA UGC GAA CCC UAC CCC UUU CGA CAU AGU CGG AUU CCA GGG AAC GCA GAA UGU AUG AGG GCG AGG CCA CUU CUU CAU AGU UUA UAU CAA GUG CGG AAA CCA CAU UCU CGA CAU GUA UCC GAU GCG CGA AGC GAU UCU UGC CGU UCG CAA GCA GAU GUU GAA CAA GUG GAA GUG CGA GUC UUA GUC CCC AAC CGG CUU GAA UUG GGC CAU GCU UCA UUU AGU UCA GCG AUG CAA CGC AUC GCA CAG UGU CGC CGC CUA UCG GAG CUU CUG GGA UAU AAC AGC GAG AGC GCC GAA UUA AGA GGU ACA GGG AUA CGG AGG AAU GGC GAA ACA CCA CUU AGA GAG CAC UGU CAC GGU GGU ACU UUC AAA GGU AAU CUC GAG AUU UCA AAA GCG GGC UGG AGC GCA GAA UUA GUU CGU UCG UUA GAC UCG AGG UCG UCU CUC UCC UCC GCG GUG CAU CGA AGA UGC CUC CAA CCG UUG UAU CAC UCC CCC UUC AAC CAU AUG AGC AUG UCG UAC GGA CGG AGC UGC UGG UGC CCG UGG CAG ACC CAC GGA GAU CCU AAC UCA UUG GGA UUA ACA CCG GGU UAU GGU AGU ACU GUA CUC AAU AGA ACU GUG CCC GCC AAU UUA GCC GAG GGU AUC UGG GUG AUU GUU GCC GUG GUU UCA UUC CCC UGU CUG ACC UCC GUC AUU CGU CAG ACU AUG CAC UCC UAC CAG GAU UAA

How many residues of Asn, His and Pro does the encoded protein contain? Give three integers separated by commas, in this order: Asn, His, Pro.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `23,24,45` (`list (rel_tol=0)`)

#### 2. `ladder_v2_rung_1/calendar` — Calendar arithmetic: counting days (Reasoning Gym)

**Domain:** `calendar` · **Source:** Reasoning Gym calendar_arithmetic (count_business_days, count_days; reasoning-gym 0.1.19) (generated; generator seed and year in task data) · **Generator:** `r1d_calendar` (`number of questions K=50`, seed `1501`) · **Selection:** mean 19371 tok, CV 0.225, correct 4/5

```text
Answer the following 50 calendar questions (Gregorian calendar; business days are Monday to Friday, no holidays).

1. Between Saturday, September 14, 2002 and Wednesday, November 27, 2002 (counting both dates), how many times does Wednesday occur? Respond with just the number.
2. Between Tuesday, April 9, 2002 and Tuesday, June 11, 2002 (counting both dates), what's the total count of business days (Monday through Friday)? Write the total number.
3. Between Saturday, April 13, 2002 and Wednesday, October 23, 2002 (counting both dates), how many times does Saturday occur? Provide the count as a number.
4. Count the occurrences of Tuesday from Tuesday, September 17 to Friday, October 18, 2002 (including both start and end dates). Give the count numerically.
5. How many Fridays are there from Wednesday, November 27, 2002 to Friday, December 6, 2002 (inclusive of both dates)? Respond with just the number.
6. Between Friday, December 6, 2002 and Wednesday, December 11, 2002 (counting both dates), how many times does Tuesday occur? Write the total number.
7. How many business days (Monday-Friday) are there from Saturday, May 4, 2002 to Monday, August 26, 2002 (inclusive of both dates)? Provide the count as a number.
8. How many Saturdays are there from Sunday, March 24, 2002 to Thursday, July 25, 2002 (inclusive of both dates)? Write the total number.
9. How many Tuesdays are there from Saturday, March 2, 2002 to Wednesday, June 26, 2002 (inclusive of both dates)? Provide the count as a number.
10. How many Saturdays are there from Friday, March 22, 2002 to Friday, September 20, 2002 (inclusive of both dates)? Express your answer as a number.
11. Between Friday, September 27, 2002 and Monday, November 18, 2002 (counting both dates), how many times does Thursday occur? Answer with a number.
12. Between Monday, May 6, 2002 and Sunday, September 22, 2002 (counting both dates), how many times does Tuesday occur? Give the count numerically.
13. How many business days (Monday-Friday) are there from Saturday, January 19, 2002 to Sunday, May 26, 2002 (inclusive of both dates)? State the amount as a number.
14. Count the occurrences of Monday from Saturday, May 18 to Tuesday, October 8, 2002 (including both start and end dates). Give the count numerically.
15. Count the occurrences of Thursday from Friday, July 5 to Sunday, November 24, 2002 (including both start and end dates). Give the count numerically.
16. How many business days (Monday-Friday) are there from Tuesday, April 16, 2002 to Friday, August 16, 2002 (inclusive of both dates)? Express your answer as a number.
17. Count the occurrences of Friday from Wednesday, January 23 to Friday, January 25, 2002 (including both start and end dates). Express your answer as a number.
18. How many Thursdays are there from Monday, December 16, 2002 to Tuesday, December 24, 2002 (inclusive of both dates)? Reply with the numerical value.
19. Count the weekdays (excluding weekends) from Monday, January 7 to Monday, May 27, 2002 (including both start and end dates). Write the total number.
20. Count the weekdays (excluding weekends) from Saturday, August 24 to Saturday, October 26, 2002 (including both start and end dates). Give the count numerically.
21. How many Saturdays are there from Monday, September 9, 2002 to Sunday, September 15, 2002 (inclusive of both dates)? State the amount as a number.
22. How many Fridays are there from Monday, June 3, 2002 to Sunday, October 6, 2002 (inclusive of both dates)? Respond with just the number.
23. Count the occurrences of Tuesday from Saturday, January 26 to Saturday, February 9, 2002 (including both start and end dates). Give the count numerically.
24. Count the weekdays (excluding weekends) from Friday, April 5 to Tuesday, September 3, 2002 (including both start and end dates). Give the count numerically.
25. Count the occurrences of Thursday from Saturday, October 5 to Wednesday, November 13, 2002 (including both start and end dates). Give the count numerically.
26. How many Fridays are there from Wednesday, September 11, 2002 to Thursday, December 26, 2002 (inclusive of both dates)? Write the total number.
27. Count the occurrences of Wednesday from Tuesday, March 26 to Saturday, April 13, 2002 (including both start and end dates). Express your answer as a number.
28. Count the occurrences of Saturday from Friday, June 28 to Friday, September 13, 2002 (including both start and end dates). Answer with a number.
29. Between Friday, May 10, 2002 and Friday, October 11, 2002 (counting both dates), what's the total count of business days (Monday through Friday)? Give the count numerically.
30. Between Wednesday, July 3, 2002 and Sunday, October 6, 2002 (counting both dates), how many times does Friday occur? Express your answer as a number.
31. How many business days (Monday-Friday) are there from Thursday, July 18, 2002 to Sunday, September 1, 2002 (inclusive of both dates)? Express your answer as a number.
32. Count the occurrences of Thursday from Friday, May 24 to Tuesday, July 30, 2002 (including both start and end dates). State the amount as a number.
33. Between Wednesday, April 24, 2002 and Saturday, August 10, 2002 (counting both dates), how many times does Wednesday occur? Answer with a number.
34. Count the occurrences of Friday from Tuesday, October 29 to Thursday, November 14, 2002 (including both start and end dates). Answer with a number.
35. Between Saturday, January 5, 2002 and Wednesday, April 10, 2002 (counting both dates), how many times does Sunday occur? Write the total number.
36. Between Wednesday, September 18, 2002 and Tuesday, December 31, 2002 (counting both dates), how many times does Sunday occur? Express your answer as a number.
37. How many business days (Monday-Friday) are there from Saturday, May 25, 2002 to Monday, July 1, 2002 (inclusive of both dates)? Give the count numerically.
38. Count the weekdays (excluding weekends) from Thursday, July 25 to Wednesday, August 14, 2002 (including both start and end dates). Express your answer as a number.
39. Between Thursday, April 18, 2002 and Thursday, October 3, 2002 (counting both dates), how many times does Sunday occur? Give the count numerically.
40. Count the occurrences of Wednesday from Tuesday, March 19 to Friday, May 3, 2002 (including both start and end dates). Answer with a number.
41. Count the weekdays (excluding weekends) from Sunday, September 15 to Tuesday, October 8, 2002 (including both start and end dates). Respond with just the number.
42. How many Saturdays are there from Sunday, December 22, 2002 to Tuesday, December 31, 2002 (inclusive of both dates)? State the amount as a number.
43. How many Fridays are there from Sunday, October 27, 2002 to Tuesday, November 19, 2002 (inclusive of both dates)? Give the count numerically.
44. Count the weekdays (excluding weekends) from Monday, May 13 to Wednesday, July 31, 2002 (including both start and end dates). Express your answer as a number.
45. Count the occurrences of Sunday from Wednesday, April 10 to Sunday, June 23, 2002 (including both start and end dates). Reply with the numerical value.
46. Between Sunday, February 10, 2002 and Wednesday, February 27, 2002 (counting both dates), how many times does Thursday occur? Reply with the numerical value.
47. Count the occurrences of Thursday from Thursday, March 21 to Thursday, March 28, 2002 (including both start and end dates). Provide the count as a number.
48. How many Sundays are there from Monday, July 1, 2002 to Wednesday, October 2, 2002 (inclusive of both dates)? Provide the count as a number.
49. Between Wednesday, August 7, 2002 and Tuesday, November 19, 2002 (counting both dates), what's the total count of business days (Monday through Friday)? State the amount as a number.
50. How many Mondays are there from Tuesday, April 9, 2002 to Tuesday, May 28, 2002 (inclusive of both dates)? Write the total number.

Give the final answer as a comma-separated list of 50 integers, one per question in order.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `11,46,28,5,2,1,81,17,17,26,7,20,90,21,20,89,1,1,101,45,1,18,2,108,5,15,3,11,111,14,32,9,16,2,14,15,26,15,24,7,17,1,3,58,11,2,2,13,75,7` (`list (rel_tol=0)`)

#### 3. `ladder_v2_rung_1/chemistry` — Salt mixture composition from mass loss

**Domain:** `chemistry` · **Source:** own generator (answer computed by code) · **Generator:** `r1_chem_mixture` (`number of samples=5`, seed `1501`) · **Selection:** mean 18604 tok, CV 0.23, correct 5/5

```text
Each sample below is a mixture of exactly two compounds. Every sample is heated strongly until its mass no longer changes. On heating the compounds behave as follows (water vapour and carbon dioxide escape completely; the solid products shown are stable and remain in the residue; nothing else happens):
  NaHCO3: 2 NaHCO3 → Na2CO3 + H2O + CO2
  CaCO3: CaCO3 → CaO + CO2
  ZnCO3: ZnCO3 → ZnO + CO2
  Na2CO3·10H2O: Na2CO3·10H2O → Na2CO3 + 10 H2O
  NaCl: NaCl does not change
  K2CO3: K2CO3 does not change

Atomic masses: H = 1.008, C = 12.011, O = 15.999, Na = 22.990, Cl = 35.45, K = 39.098, Ca = 40.078, Zn = 65.38.

Samples (initial mass of the mixture; mass of the solid residue after heating):
1. 22.28 g of a mixture of ZnCO3 and NaCl; mass of the residue 17.98 g.
2. 14.18 g of a mixture of NaHCO3 and NaCl; mass of the residue 9.94 g.
3. 25.72 g of a mixture of CaCO3 and K2CO3; mass of the residue 21.99 g.
4. 18.68 g of a mixture of Na2CO3·10H2O and NaHCO3; mass of the residue 10.32 g.
5. 9.70 g of a mixture of CaCO3 and NaCl; mass of the residue 8.16 g.

For each sample, find the mass percentage of the FIRST-named compound in the original mixture. Use the atomic masses above and keep at least 5 significant figures in intermediate results. Give the 5 percentages rounded to 1 decimal place, separated by commas, in the order of the samples.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `55.0,81.0,33.0,30.1,36.1` (`list (rel_tol=0.003)`)

#### 4. `ladder_v2_rung_1/computer_science` — Stack machine program execution

**Domain:** `computer_science` · **Source:** own generator (answer computed by code) · **Generator:** `r1_cs_stack` (`number of instructions=490`, seed `1501`) · **Selection:** mean 19604 tok, CV 0.224, correct 5/5

```text
A stack machine holds a stack of integers, initially empty. It executes the instructions below once, in order (there are no jumps). Instruction semantics:
  PUSH k — push the integer k;
  ADD — pop x (the top), pop y, push y + x;
  SUB — pop x (the top), pop y, push y − x;
  MUL — pop x (the top), pop y, push y × x;
  DUP — push a copy of the top element;
  OVER — push a copy of the element just below the top;
  SWAP — exchange the two top elements;
  POP — remove the top element.
Every instruction is valid at the point where it is executed (the stack never underflows).

Program (490 instructions):
  1. PUSH 20
  2. DUP
  3. OVER
  4. SWAP
  5. DUP
  6. PUSH 1
  7. DUP
  8. SUB
  9. SUB
 10. MUL
 11. PUSH 7
 12. MUL
 13. ADD
 14. SUB
 15. DUP
 16. SWAP
 17. PUSH 8
 18. DUP
 19. PUSH 12
 20. DUP
 21. POP
 22. ADD
 23. SUB
 24. DUP
 25. ADD
 26. PUSH 14
 27. SUB
 28. ADD
 29. SWAP
 30. ADD
 31. DUP
 32. ADD
 33. PUSH 4
 34. PUSH 5
 35. OVER
 36. SUB
 37. ADD
 38. POP
 39. PUSH 14
 40. ADD
 41. PUSH 7
 42. ADD
 43. PUSH 9
 44. SUB
 45. DUP
 46. PUSH 18
 47. SUB
 48. PUSH 10
 49. OVER
 50. SUB
 51. ADD
 52. PUSH 14
 53. ADD
 54. PUSH 13
 55. ADD
 56. SUB
 57. PUSH 12
 58. SWAP
 59. PUSH 6
 60. ADD
 61. PUSH 6
 62. POP
 63. PUSH 1
 64. DUP
 65. SWAP
 66. SUB
 67. SUB
 68. PUSH 18
 69. PUSH 6
 70. DUP
 71. OVER
 72. OVER
 73. POP
 74. ADD
 75. OVER
 76. ADD
 77. DUP
 78. SWAP
 79. MUL
 80. PUSH 13
 81. POP
 82. SUB
 83. POP
 84. PUSH 4
 85. POP
 86. SWAP
 87. ADD
 88. SWAP
 89. DUP
 90. POP
 91. ADD
 92. PUSH 2
 93. PUSH 8
 94. PUSH 19
 95. ADD
 96. PUSH 5
 97. PUSH 16
 98. DUP
 99. SUB
100. POP
101. PUSH 5
102. SUB
103. MUL
104. PUSH 15
105. POP
106. OVER
107. SUB
108. DUP
109. SUB
110. DUP
111. PUSH 10
112. PUSH 13
113. OVER
114. SWAP
115. SUB
116. SUB
117. PUSH 12
118. MUL
119. SWAP
120. ADD
121. SWAP
122. DUP
123. PUSH 6
124. POP
125. PUSH 14
126. SWAP
127. SUB
128. SWAP
129. POP
130. DUP
131. MUL
132. SWAP
133. ADD
134. DUP
135. SUB
136. MUL
137. ADD
138. DUP
139. SUB
140. PUSH 7
141. OVER
142. PUSH 8
143. ADD
144. PUSH 14
145. ADD
146. PUSH 2
147. POP
148. ADD
149. PUSH 19
150. OVER
151. OVER
152. OVER
153. SWAP
154. SWAP
155. MUL
156. SUB
157. PUSH 6
158. PUSH 20
159. ADD
160. SUB
161. POP
162. ADD
163. ADD
164. PUSH 11
165. DUP
166. ADD
167. SWAP
168. DUP
169. OVER
170. PUSH 17
171. ADD
172. ADD
173. OVER
174. PUSH 11
175. POP
176. PUSH 9
177. SUB
178. SUB
179. MUL
180. OVER
181. DUP
182. PUSH 19
183. OVER
184. SUB
185. SUB
186. PUSH 6
187. ADD
188. DUP
189. PUSH 5
190. ADD
191. ADD
192. MUL
193. ADD
194. OVER
195. SUB
196. SUB
197. PUSH 11
198. PUSH 18
199. PUSH 14
200. OVER
201. PUSH 9
202. SUB
203. OVER
204. MUL
205. OVER
206. ADD
207. OVER
208. SWAP
209. SWAP
210. SUB
211. PUSH 17
212. MUL
213. ADD
214. PUSH 5
215. SWAP
216. PUSH 17
217. ADD
218. PUSH 13
219. ADD
220. SWAP
221. SUB
222. PUSH 13
223. PUSH 15
224. SUB
225. PUSH 15
226. ADD
227. PUSH 13
228. SUB
229. PUSH 9
230. SUB
231. PUSH 5
232. MUL
233. PUSH 7
234. SWAP
235. SWAP
236. OVER
237. SUB
238. SWAP
239. SWAP
240. OVER
241. SUB
242. MUL
243. SUB
244. SUB
245. PUSH 17
246. SUB
247. POP
248. POP
249. DUP
250. PUSH 15
251. SWAP
252. SUB
253. ADD
254. DUP
255. OVER
256. PUSH 17
257. POP
258. POP
259. PUSH 20
260. SUB
261. DUP
262. PUSH 11
263. PUSH 7
264. ADD
265. OVER
266. SWAP
267. ADD
268. DUP
269. DUP
270. ADD
271. PUSH 9
272. POP
273. PUSH 3
274. ADD
275. OVER
276. ADD
277. PUSH 18
278. ADD
279. SUB
280. OVER
281. ADD
282. DUP
283. PUSH 19
284. SUB
285. PUSH 8
286. SUB
287. PUSH 11
288. SWAP
289. MUL
290. SWAP
291. SUB
292. PUSH 1
293. ADD
294. SWAP
295. POP
296. SUB
297. SWAP
298. POP
299. PUSH 3
300. DUP
301. SUB
302. SUB
303. DUP
304. ADD
305. PUSH 7
306. ADD
307. DUP
308. ADD
309. PUSH 7
310. DUP
311. ADD
312. PUSH 4
313. SUB
314. PUSH 17
315. SWAP
316. PUSH 16
317. ADD
318. SUB
319. DUP
320. ADD
321. SUB
322. DUP
323. SWAP
324. SWAP
325. ADD
326. PUSH 6
327. POP
328. PUSH 12
329. SUB
330. DUP
331. PUSH 20
332. PUSH 7
333. MUL
334. SUB
335. PUSH 4
336. SUB
337. SUB
338. PUSH 16
339. SWAP
340. MUL
341. PUSH 18
342. SWAP
343. POP
344. PUSH 9
345. POP
346. DUP
347. ADD
348. PUSH 7
349. SUB
350. DUP
351. MUL
352. PUSH 12
353. DUP
354. SWAP
355. SUB
356. SUB
357. DUP
358. POP
359. PUSH 14
360. POP
361. PUSH 2
362. SWAP
363. DUP
364. SUB
365. OVER
366. OVER
367. ADD
368. POP
369. PUSH 8
370. ADD
371. POP
372. PUSH 10
373. PUSH 3
374. ADD
375. PUSH 7
376. OVER
377. POP
378. ADD
379. SUB
380. DUP
381. POP
382. PUSH 1
383. DUP
384. PUSH 6
385. DUP
386. SUB
387. SUB
388. SWAP
389. SUB
390. MUL
391. PUSH 11
392. MUL
393. PUSH 13
394. DUP
395. SWAP
396. SUB
397. SUB
398. PUSH 12
399. ADD
400. PUSH 16
401. PUSH 6
402. SUB
403. ADD
404. PUSH 4
405. POP
406. PUSH 14
407. PUSH 17
408. ADD
409. SUB
410. PUSH 3
411. ADD
412. PUSH 2
413. PUSH 4
414. SUB
415. PUSH 20
416. PUSH 9
417. SUB
418. PUSH 9
419. PUSH 15
420. DUP
421. ADD
422. PUSH 8
423. SUB
424. DUP
425. SWAP
426. ADD
427. MUL
428. MUL
429. SUB
430. PUSH 7
431. ADD
432. PUSH 9
433. ADD
434. PUSH 4
435. SWAP
436. OVER
437. SWAP
438. PUSH 3
439. ADD
440. OVER
441. ADD
442. ADD
443. SUB
444. DUP
445. OVER
446. PUSH 19
447. ADD
448. DUP
449. PUSH 15
450. SUB
451. PUSH 1
452. SUB
453. PUSH 10
454. OVER
455. SWAP
456. POP
457. OVER
458. OVER
459. SUB
460. OVER
461. MUL
462. POP
463. ADD
464. PUSH 4
465. SWAP
466. SUB
467. SUB
468. PUSH 12
469. POP
470. OVER
471. SUB
472. SUB
473. POP
474. POP
475. DUP
476. PUSH 11
477. DUP
478. DUP
479. DUP
480. SUB
481. SUB
482. ADD
483. ADD
484. SUB
485. PUSH 20
486. PUSH 8
487. POP
488. SUB
489. DUP
490. ADD

What integer is on top of the stack after the last instruction? Give it as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-84` (`num (rel_tol=0)`)

#### 5. `ladder_v2_rung_1/cryptography` — Diffie-Hellman: shared key via discrete logarithm

**Domain:** `cryptography` · **Source:** own generator (answer computed by code) · **Generator:** `r1_crypto_dh` (`prime modulus p=701`, seed `1500`) · **Selection:** mean 18950 tok, CV 0.19, correct 5/5

```text
Alice and Bob run a textbook Diffie–Hellman key exchange with the public prime p = 701 and the public generator g = 3 (a primitive root modulo p). Alice picks a secret exponent a and publishes A = g^a mod p = 288; Bob picks a secret exponent b and publishes B = g^b mod p = 202 (1 ≤ a, b ≤ p − 2). The shared secret is K = g^(a·b) mod p = B^a mod p = A^b mod p.

Recover the shared secret K (you will need to find one of the secret exponents, e.g. by computing successive powers of g modulo p). Give K as an integer between 0 and p − 1.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `147` (`num (rel_tol=0)`)

#### 6. `ladder_v2_rung_1/economics` — Cournot equilibrium with inactive firms

**Domain:** `economics` · **Source:** own generator (answer computed by code) · **Generator:** `r1_econ_cournot` (`number of firms=150`, seed `1501`) · **Selection:** mean 19728 tok, CV 0.167, correct 5/5

```text
150 firms compete in quantities (Cournot) in a market with inverse demand P = 5624 − 3·Q, where Q is the total quantity. Each firm i has a constant marginal cost c_i and no fixed cost, and chooses its quantity q_i ≥ 0 simultaneously to maximise its own profit (P − c_i)·q_i. Marginal costs:
  Firm 1: c = 25
  Firm 2: c = 84
  Firm 3: c = 68
  Firm 4: c = 50
  Firm 5: c = 179
  Firm 6: c = 143
  Firm 7: c = 112
  Firm 8: c = 70
  Firm 9: c = 177
  Firm 10: c = 50
  Firm 11: c = 92
  Firm 12: c = 109
  Firm 13: c = 93
  Firm 14: c = 146
  Firm 15: c = 117
  Firm 16: c = 168
  Firm 17: c = 107
  Firm 18: c = 64
  Firm 19: c = 178
  Firm 20: c = 141
  Firm 21: c = 89
  Firm 22: c = 47
  Firm 23: c = 144
  Firm 24: c = 33
  Firm 25: c = 143
  Firm 26: c = 143
  Firm 27: c = 93
  Firm 28: c = 173
  Firm 29: c = 85
  Firm 30: c = 39
  Firm 31: c = 145
  Firm 32: c = 85
  Firm 33: c = 144
  Firm 34: c = 170
  Firm 35: c = 92
  Firm 36: c = 171
  Firm 37: c = 80
  Firm 38: c = 106
  Firm 39: c = 158
  Firm 40: c = 53
  Firm 41: c = 95
  Firm 42: c = 167
  Firm 43: c = 96
  Firm 44: c = 157
  Firm 45: c = 173
  Firm 46: c = 71
  Firm 47: c = 102
  Firm 48: c = 178
  Firm 49: c = 102
  Firm 50: c = 176
  Firm 51: c = 147
  Firm 52: c = 170
  Firm 53: c = 156
  Firm 54: c = 89
  Firm 55: c = 66
  Firm 56: c = 151
  Firm 57: c = 163
  Firm 58: c = 77
  Firm 59: c = 158
  Firm 60: c = 161
  Firm 61: c = 71
  Firm 62: c = 81
  Firm 63: c = 81
  Firm 64: c = 45
  Firm 65: c = 172
  Firm 66: c = 142
  Firm 67: c = 31
  Firm 68: c = 110
  Firm 69: c = 174
  Firm 70: c = 159
  Firm 71: c = 46
  Firm 72: c = 162
  Firm 73: c = 165
  Firm 74: c = 148
  Firm 75: c = 90
  Firm 76: c = 172
  Firm 77: c = 45
  Firm 78: c = 55
  Firm 79: c = 168
  Firm 80: c = 85
  Firm 81: c = 152
  Firm 82: c = 99
  Firm 83: c = 149
  Firm 84: c = 97
  Firm 85: c = 144
  Firm 86: c = 47
  Firm 87: c = 154
  Firm 88: c = 143
  Firm 89: c = 176
  Firm 90: c = 59
  Firm 91: c = 164
  Firm 92: c = 87
  Firm 93: c = 103
  Firm 94: c = 55
  Firm 95: c = 51
  Firm 96: c = 98
  Firm 97: c = 36
  Firm 98: c = 158
  Firm 99: c = 108
  Firm 100: c = 157
  Firm 101: c = 40
  Firm 102: c = 49
  Firm 103: c = 175
  Firm 104: c = 157
  Firm 105: c = 177
  Firm 106: c = 145
  Firm 107: c = 150
  Firm 108: c = 67
  Firm 109: c = 61
  Firm 110: c = 50
  Firm 111: c = 177
  Firm 112: c = 110
  Firm 113: c = 173
  Firm 114: c = 153
  Firm 115: c = 147
  Firm 116: c = 176
  Firm 117: c = 45
  Firm 118: c = 174
  Firm 119: c = 47
  Firm 120: c = 38
  Firm 121: c = 170
  Firm 122: c = 65
  Firm 123: c = 176
  Firm 124: c = 97
  Firm 125: c = 27
  Firm 126: c = 96
  Firm 127: c = 120
  Firm 128: c = 172
  Firm 129: c = 89
  Firm 130: c = 106
  Firm 131: c = 163
  Firm 132: c = 107
  Firm 133: c = 75
  Firm 134: c = 52
  Firm 135: c = 33
  Firm 136: c = 50
  Firm 137: c = 76
  Firm 138: c = 175
  Firm 139: c = 114
  Firm 140: c = 44
  Firm 141: c = 84
  Firm 142: c = 77
  Firm 143: c = 119
  Firm 144: c = 157
  Firm 145: c = 166
  Firm 146: c = 88
  Firm 147: c = 54
  Firm 148: c = 177
  Firm 149: c = 64
  Firm 150: c = 31

In the Nash equilibrium some high-cost firms may find it optimal to produce zero. Find the equilibrium market price P. Give it exactly, as a reduced fraction p/q (or an integer).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `5960/43` (`num (rel_tol=0)`)

#### 7. `ladder_v2_rung_1/finance` — Loan balance with prepayments

**Domain:** `finance` · **Source:** own generator (answer computed by code) · **Generator:** `r1_fin_loan` (`number of months=84`, seed `1000`) · **Selection:** mean 18561 tok, CV 0.127, correct 5/5

```text
A loan has an outstanding balance of $53947.92 at the start of month 1. The nominal annual interest rate is 7.80%, i.e. the monthly interest rate is 0.65%. Every month the following happens, in this order:
  1. interest = (balance at the start of the month) × (monthly rate in effect for that month), rounded to the nearest cent (half a cent rounds up);
  2. the interest is added to the balance and the regular payment of $445.00 is subtracted;
  3. if an extra prepayment is scheduled for that month, it is subtracted as well.
The balance after step 3 is the balance at the start of the next month. The regular payment stays $445.00 for the whole period. Scheduled events:
- At the end of month 3, after the regular payment, an extra prepayment of $1280.00 is made.
- At the end of month 8, after the regular payment, an extra prepayment of $2394.09 is made.
- At the end of month 10, after the regular payment, an extra prepayment of $215.00 is made.
- Starting with month 26, the monthly interest rate becomes 0.55% (annual 6.60%).
- Starting with month 27, the monthly interest rate becomes 0.50% (annual 6.00%).
- Starting with month 32, the monthly interest rate becomes 0.45% (annual 5.40%).
- Starting with month 36, the monthly interest rate becomes 0.40% (annual 4.80%).
- At the end of month 39, after the regular payment, an extra prepayment of $2137.00 is made.
- Starting with month 41, the monthly interest rate becomes 0.50% (annual 6.00%).
- At the end of month 57, after the regular payment, an extra prepayment of $1858.98 is made.
- At the end of month 70, after the regular payment, an extra prepayment of $722.00 is made.
- Starting with month 79, the monthly interest rate becomes 0.60% (annual 7.20%).
- Starting with month 81, the monthly interest rate becomes 0.75% (annual 9.00%).
- Starting with month 82, the monthly interest rate becomes 0.65% (annual 7.80%).

What is the outstanding balance at the end of month 84 (after all steps of month 84)? Give the amount in dollars with exactly two decimals, without the $ sign and without thousands separators (e.g. 12345.67).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `26960.19` (`num (rel_tol=0)`)

#### 8. `ladder_v2_rung_1/genetics` — Selection in a one-locus model

**Domain:** `genetics` · **Source:** own generator (answer computed by code) · **Generator:** `r1_gen_selection` (`number of generations=10`, seed `1000`) · **Selection:** mean 19072 tok, CV 0.159, correct 5/5

```text
A diploid population has one locus with two alleles, A and a. Genotype fitnesses (relative viabilities) are w(AA) = 0.70, w(Aa) = 0.80, w(aa) = 0.95. Generations are discrete and non-overlapping, mating is random (Hardy–Weinberg proportions among zygotes), there is no mutation, migration or drift. If p is the frequency of A in one generation, the frequency in the next generation is

  p' = (p²·w(AA) + p·q·w(Aa)) / (p²·w(AA) + 2·p·q·w(Aa) + q²·w(aa)),  where q = 1 − p.

The initial frequency is p₀ = 0.88. Rounding rule: after computing each generation, round p' to 4 decimal places (round half up) and use this rounded value for the next generation.

What is the frequency of A after 10 generations (p_10)? Give it rounded to 4 decimal places.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `0.6379` (`num (rel_tol=0.001)`)

#### 9. `ladder_v2_rung_1/linguistics` — Sorting words by an invented alphabet

**Domain:** `linguistics` · **Source:** own generator (answer computed by code) · **Generator:** `r1_ling_alphabet` (`number of words=79`, seed `1000`) · **Selection:** mean 19799 tok, CV 0.158, correct 5/5

```text
An invented language uses only the following 12 letters, and its alphabetical order is (from first to last):

  b < n < z < o < i < p < t < u < e < r < k < d

Words are compared letter by letter from the left: at the first position where they differ, the word whose letter comes earlier in this alphabet comes first. (No word in the list is a beginning of another.)

Sort the following 79 words in increasing alphabetical order of this language:

kbozpuz, bozore, kndub, doneti, tzodu, kbi, tiu, kboez, kir, kndp, bubob, ziper, potib, ponib, kbozour, koi, boriru, zitin, tzopk, kboepzrr, nuritzi, ponetd, zizzui, kurii, kize, kbkor, rzrn, ponkbk, nuribeb, zipd, kboeood, porik, tzke, rubobuk, tedoi, potinp, poneb, dozu, kndudu, kbok, ribuz, teno, konikb, zitio, zin, rido, bunou, ponorbn, buzizuo, ponozi, kiden, kut, poneu, koe, zipnn, kotri, tio, kiori, rinbt, kod, kuniti, ponuzz, tekzud, bir, kokn, kuuzk, kop, tzkn, zipipt, rit, kbrer, zir, tenpdpe, kond, bopo, ribbbei, nee, potiz, bipi

Give the sorted words separated by commas, first word first.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `bozore,bopo,boriru,bipi,bir,bubob,bunou,buzizuo,nuribeb,nuritzi,nee,zin,zizzui,zipnn,zipipt,ziper,zipd,zitin,zitio,zir,ponozi,ponorbn,ponib,ponuzz,poneb,ponetd,poneu,ponkbk,potib,potinp,potiz,porik,tzopk,tzodu,tzkn,tzke,tio,tiu,teno,tenpdpe,tekzud,tedoi,rzrn,ribbbei,ribuz,rinbt,rit,rido,rubobuk,kbozour,kbozpuz,kboez,kboeood,kboepzrr,kbok,kbi,kbrer,kbkor,kndp,kndub,kndudu,konikb,kond,koi,kop,kotri,koe,kokn,kod,kize,kiori,kir,kiden,kuniti,kut,kuuzk,kurii,doneti,dozu` (`list`)

#### 10. `ladder_v2_rung_1/music` — Just intonation: frequency of the last note

**Domain:** `music` · **Source:** own generator (answer computed by code) · **Generator:** `r1_music_just` (`number of notes=61`, seed `1501`) · **Selection:** mean 19516 tok, CV 0.2, correct 4/5

```text
A melody is played starting on A4 tuned to 440 Hz. Every next note is tuned relative to the note immediately before it, using the just-intonation ratio of the interval between them: multiply by the ratio when the melody goes up, divide when it goes down, keep the frequency for a repeated note. Intervals are measured in semitones (C4 = middle C; within an octave C–D, D–E, F–G, G–A, A–B are 2 semitones and E–F, B–C are 1 semitone; the octave number increases from B to C). Use exactly these ratios:
   0 semitones: 1/1
   1 semitones: 16/15
   2 semitones: 9/8
   3 semitones: 6/5
   4 semitones: 5/4
   5 semitones: 4/3
   6 semitones: 45/32
   7 semitones: 3/2
   8 semitones: 8/5
   9 semitones: 5/3
  10 semitones: 16/9
  11 semitones: 15/8
  12 semitones: 2/1

The melody (61 notes):
A4 E4 D4 E4 D4 G3 B3 D4 A4 G4 F4 F4 F5 E5 E4 C4 D4 B3 C4 D4 D5 G5 D5 B4 B3 D4 E4 F4 A4 C5 F4 C5 E5 D5 D5 B4 D5 B4 E4 G4 E4 B3 G3 A3 D4 A3 C4 F4 A4 D4 D4 E4 E4 A4 D5 D4 B3 A3 G3 B3 C4

What is the frequency of the last note? Give it as a reduced fraction a/b in Hz (or an integer if b = 1).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `563200/2187` (`num (rel_tol=0)`)

</details>

### Rung 2 — Physics sections (`bench/ladder/set_v2/rung_2.jsonl`)

| # | ID | Domain | Title | Source | Check | Reference Answer |
|---:|---|---|---|---|---|---|
| 1 | `ladder_v2_rung_2/atomic_physics` | `atomic_physics` | Wavelengths of hydrogen-like ions | own generator (answer computed by code) | `list (rel_tol=0.002)` | `62.792,30.3756,62.792,60.1375,2.60362,121.502,102.518,207...` |
| 2 | `ladder_v2_rung_2/calorimetry` | `calorimetry` | Heat balance equation | own generator (answer computed by code) | `num (rel_tol=0.002)` | `83.9327` |
| 3 | `ladder_v2_rung_2/collisions` | `collisions` | Sequence of cart collisions | own generator (answer computed by code) | `list (rel_tol=0)` | `-3,-3,-3,-2,-5,-4,-4,4,9/4,11/4,7/2,-26/5,-21/5,9,-3,12/5...` |
| 4 | `ladder_v2_rung_2/fluid_dynamics` | `fluid_dynamics` | Pressure in a pipeline | own generator (answer computed by code) | `num (rel_tol=0.002)` | `338.292` |
| 5 | `ladder_v2_rung_2/geometric_optics` | `geometric_optics` | Image formation in a thin-lens system | own generator (answer computed by code) | `num (rel_tol=0)` | `28` |
| 6 | `ladder_v2_rung_2/mechanics_friction` | `mechanics_friction` | Block on a track with friction | own generator (answer computed by code) | `num (rel_tol=0.002)` | `8.75385` |
| 7 | `ladder_v2_rung_2/quantum_mechanics` | `quantum_mechanics` | Number of states in a cubic box | own generator (answer computed by code) | `num (rel_tol=0)` | `4052` |
| 8 | `ladder_v2_rung_2/rigid_body` | `rigid_body` | Moment of inertia of a composite body | own generator (answer computed by code) | `num (rel_tol=0)` | `38713/6` |
| 9 | `ladder_v2_rung_2/special_relativity` | `special_relativity` | Relativistic velocity addition | own generator (answer computed by code) | `num (rel_tol=0)` | `3197/4093` |
| 10 | `ladder_v2_rung_2/waves_acoustics` | `waves_acoustics` | Doppler effect | own generator (answer computed by code) | `list (rel_tol=0.002)` | `243.566,1367.75,668.621,1880.53,502.097,782.227,214.923,1...` |

<details>
<summary>Full problem statements (10 tasks)</summary>

#### 1. `ladder_v2_rung_2/atomic_physics` — Wavelengths of hydrogen-like ions

**Domain:** `atomic_physics` · **Source:** own generator (answer computed by code) · **Generator:** `r2_hydrogenlike_lines` (`number of transitions K=35`, seed `2000`) · **Selection:** mean 19016 tok, CV 0.172, correct 5/5

```text
For each of the following 35 transitions in a hydrogen-like ion (one electron, nuclear charge Z), find the wavelength of the emitted photon. Use the Rydberg formula 1/λ = R·Z²·(1/n_f² − 1/n_i²) with R = 1.0973731568·10^7 m⁻¹ (infinitely heavy nucleus; ignore reduced-mass, fine-structure and all other corrections).

1. Z = 4, transition n = 7 → n = 3
2. Z = 6, transition n = 6 → n = 3
3. Z = 4, transition n = 7 → n = 3
4. Z = 6, transition n = 7 → n = 4
5. Z = 6, transition n = 6 → n = 1
6. Z = 3, transition n = 6 → n = 3
7. Z = 1, transition n = 3 → n = 1
8. Z = 6, transition n = 6 → n = 5
9. Z = 8, transition n = 11 → n = 5
10. Z = 3, transition n = 7 → n = 2
11. Z = 7, transition n = 8 → n = 3
12. Z = 2, transition n = 5 → n = 4
13. Z = 1, transition n = 6 → n = 4
14. Z = 6, transition n = 8 → n = 2
15. Z = 7, transition n = 7 → n = 2
16. Z = 8, transition n = 7 → n = 2
17. Z = 4, transition n = 6 → n = 4
18. Z = 1, transition n = 10 → n = 4
19. Z = 5, transition n = 4 → n = 1
20. Z = 3, transition n = 10 → n = 4
21. Z = 1, transition n = 6 → n = 4
22. Z = 6, transition n = 7 → n = 4
23. Z = 8, transition n = 9 → n = 5
24. Z = 2, transition n = 7 → n = 4
25. Z = 7, transition n = 8 → n = 5
26. Z = 2, transition n = 4 → n = 1
27. Z = 4, transition n = 5 → n = 3
28. Z = 1, transition n = 10 → n = 5
29. Z = 6, transition n = 10 → n = 5
30. Z = 3, transition n = 3 → n = 1
31. Z = 7, transition n = 8 → n = 2
32. Z = 4, transition n = 6 → n = 4
33. Z = 6, transition n = 4 → n = 3
34. Z = 7, transition n = 7 → n = 2
35. Z = 6, transition n = 8 → n = 3

Give the 35 wavelengths in nanometres, each with 4 significant figures, in the order listed, as plain decimal numbers (no units, no exponent notation, no thousands separators) separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `62.792,30.3756,62.792,60.1375,2.60362,121.502,102.518,207.106,44.8663,44.1008,19.4764,1012.52,2624.45,10.8002,8.10015,6.20168,164.028,1735.75,3.88807,192.861,2624.45,60.1375,51.4876,541.237,76.2966,24.3005,80.0918,3037.56,84.3766,11.3908,7.93484,164.028,52.0724,8.10015,26.5096` (`list (rel_tol=0.002)`)

#### 2. `ladder_v2_rung_2/calorimetry` — Heat balance equation

**Domain:** `calorimetry` · **Source:** own generator (answer computed by code) · **Generator:** `r2_calorimetry` (`number of bodies N=18`, seed `2500`) · **Selection:** mean 19183 tok, CV 0.245, correct 5/5

```text
The following 18 bodies are brought into thermal contact inside a thermally insulated container of negligible heat capacity, at a pressure of 1 atm (water melts at 0 °C and boils at 100 °C):
1. glass: mass 210 g, initial temperature 42 °C, specific heat 840 J/(kg·K)
2. ice: mass 32 g, initial temperature -10 °C
3. brass: mass 316 g, initial temperature 19 °C, specific heat 380 J/(kg·K)
4. liquid water: mass 153 g, initial temperature 63 °C
5. liquid water: mass 367 g, initial temperature 12 °C
6. copper: mass 409 g, initial temperature 99 °C, specific heat 385 J/(kg·K)
7. water vapour (steam): mass 12 g, initial temperature 138 °C
8. brass: mass 578 g, initial temperature 53 °C, specific heat 380 J/(kg·K)
9. liquid water: mass 60 g, initial temperature 73 °C
10. lead: mass 827 g, initial temperature -14 °C, specific heat 129 J/(kg·K)
11. granite: mass 679 g, initial temperature 101 °C, specific heat 790 J/(kg·K)
12. water vapour (steam): mass 36 g, initial temperature 118 °C
13. glass: mass 922 g, initial temperature 138 °C, specific heat 840 J/(kg·K)
14. liquid water: mass 250 g, initial temperature 23 °C
15. copper: mass 801 g, initial temperature 113 °C, specific heat 385 J/(kg·K)
16. water vapour (steam): mass 30 g, initial temperature 110 °C
17. zinc: mass 574 g, initial temperature 13 °C, specific heat 388 J/(kg·K)
18. iron: mass 233 g, initial temperature 223 °C, specific heat 449 J/(kg·K)

Constants: specific heat of liquid water 4186 J/(kg·K), of ice 2100 J/(kg·K), of steam 2010 J/(kg·K); latent heat of fusion of ice 3.34·10^5 J/kg; latent heat of vaporisation of water 2.26·10^6 J/kg. The other bodies are solids that do not change phase; their specific heats are given. It is guaranteed that in the final equilibrium all the ice has melted and all the steam has condensed, and the final temperature is strictly between 0 °C and 100 °C.

Find the final equilibrium temperature in °C with 4 significant figures.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `83.9327` (`num (rel_tol=0.002)`)

#### 3. `ladder_v2_rung_2/collisions` — Sequence of cart collisions

**Domain:** `collisions` · **Source:** own generator (answer computed by code) · **Generator:** `r2_cart_collisions` (`number of collisions K=36`, seed `2501`) · **Selection:** mean 20411 tok, CV 0.164, correct 4/5

```text
38 carts move along a straight horizontal frictionless track. They are numbered 1 to 38 from left to right; velocities are positive to the right and negative to the left.
cart 1: mass 2 kg, initial velocity -3 m/s
cart 2: mass 3 kg, initial velocity -2 m/s
cart 3: mass 3 kg, initial velocity -4 m/s
cart 4: mass 2 kg, initial velocity -2 m/s
cart 5: mass 2 kg, initial velocity 4 m/s
cart 6: mass 2 kg, initial velocity -4 m/s
cart 7: mass 2 kg, initial velocity -5 m/s
cart 8: mass 2 kg, initial velocity -4 m/s
cart 9: mass 1 kg, initial velocity 3 m/s
cart 10: mass 3 kg, initial velocity 6 m/s
cart 11: mass 1 kg, initial velocity -1 m/s
cart 12: mass 2 kg, initial velocity 5 m/s
cart 13: mass 3 kg, initial velocity -3 m/s
cart 14: mass 1 kg, initial velocity -1 m/s
cart 15: mass 2 kg, initial velocity -1 m/s
cart 16: mass 3 kg, initial velocity -5 m/s
cart 17: mass 3 kg, initial velocity 5 m/s
cart 18: mass 3 kg, initial velocity 5 m/s
cart 19: mass 2 kg, initial velocity 1 m/s
cart 20: mass 3 kg, initial velocity 1 m/s
cart 21: mass 2 kg, initial velocity 0 m/s
cart 22: mass 3 kg, initial velocity -4 m/s
cart 23: mass 3 kg, initial velocity 1 m/s
cart 24: mass 3 kg, initial velocity -1 m/s
cart 25: mass 2 kg, initial velocity -2 m/s
cart 26: mass 2 kg, initial velocity -4 m/s
cart 27: mass 3 kg, initial velocity -3 m/s
cart 28: mass 3 kg, initial velocity -2 m/s
cart 29: mass 1 kg, initial velocity -2 m/s
cart 30: mass 2 kg, initial velocity -4 m/s
cart 31: mass 1 kg, initial velocity 6 m/s
cart 32: mass 3 kg, initial velocity 6 m/s
cart 33: mass 1 kg, initial velocity 0 m/s
cart 34: mass 2 kg, initial velocity 6 m/s
cart 35: mass 1 kg, initial velocity 3 m/s
cart 36: mass 3 kg, initial velocity -6 m/s
cart 37: mass 2 kg, initial velocity -4 m/s
cart 38: mass 1 kg, initial velocity 1 m/s

The following 36 collisions take place, in exactly this order, and no others:
1. carts 6 and 7: elastic collision
2. carts 2 and 3: perfectly inelastic collision (they stick together)
3. carts 18 and 19: elastic collision
4. carts 20 and 21: elastic collision
5. carts 10 and 11: elastic collision
6. carts 24 and 25: elastic collision
7. carts 11 and 12: elastic collision
8. carts 29 and 30: elastic collision
9. carts 23 and 24: elastic collision
10. carts 32 and 33: elastic collision
11. carts 31 and 32: elastic collision
12. carts 17 and 18: elastic collision
13. carts 9 and 10: elastic collision
14. carts 15 and 16: elastic collision
15. carts 28 and 29: elastic collision
16. carts 33 and 34: elastic collision
17. carts 29 and 30: elastic collision
18. carts 27 and 28: elastic collision
19. carts 34 and 35: elastic collision
20. carts 12 and 13: elastic collision
21. carts 28 and 29: elastic collision
22. carts 5 and 6: elastic collision
23. carts 13 and 14: elastic collision
24. carts 35 and 36: elastic collision
25. carts 6 and 7: elastic collision
26. carts 7 and 8: elastic collision
27. carts 34 and 35: elastic collision
28. carts 14 and 15: elastic collision
29. carts 13 and 14: elastic collision
30. carts 25 and 26: elastic collision
31. carts 36 and 37: elastic collision
32. carts 15 and 16: elastic collision
33. carts 16 and 17: perfectly inelastic collision (they stick together)
34. carts 37 and 38: elastic collision
35. carts 24 and 25: elastic collision
36. carts 23 and 24: perfectly inelastic collision (they stick together)

Carts that have stuck together move afterwards as one rigid body. When a cart belonging to such a body is named in a later collision, the whole body takes part (the collision is between the whole body on the left and the whole body on the right). Every collision is one-dimensional and instantaneous; in each listed collision the two bodies approach each other.

Find the velocities of carts 1, 2, …, 38 right after the last listed collision, in m/s. Give exact values (integers or reduced fractions p/q, with a minus sign for leftward motion), in the order of the cart numbers, separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-3,-3,-3,-2,-5,-4,-4,4,9/4,11/4,7/2,-26/5,-21/5,9,-3,12/5,12/5,5,29/5,1/5,6/5,-4,-12/5,-12/5,2,-4/5,-10/3,-19/6,-17/6,-4/3,3/2,9/2,5,-23/3,65/6,-17/6,5/3,11/3` (`list (rel_tol=0)`)

#### 4. `ladder_v2_rung_2/fluid_dynamics` — Pressure in a pipeline

**Domain:** `fluid_dynamics` · **Source:** own generator (answer computed by code) · **Generator:** `r2_pipeline_bernoulli` (`number of sections N=6`, seed `2501`) · **Selection:** mean 20999 tok, CV 0.211, correct 5/5

```text
Water (density 1000 kg/m³, incompressible) flows steadily at a volume flow rate of 20 L/s through a pipeline of 6 sections connected one after another:
section 1: cross-section 153 cm², centreline elevation 3.2 m; loss coefficient of the connection to section 2: K = 1.4
section 2: cross-section 239 cm², centreline elevation 0.5 m; loss coefficient of the connection to section 3: K = 1.2
section 3: cross-section 88 cm², centreline elevation -0.7 m; loss coefficient of the connection to section 4: K = 1.1
section 4: cross-section 210 cm², centreline elevation -6.4 m; loss coefficient of the connection to section 5: K = 0.3
section 5: cross-section 274 cm², centreline elevation 1.6 m; loss coefficient of the connection to section 6: K = 0.2
section 6: cross-section 244 cm², centreline elevation -4.7 m

In every section the speed is uniform over the cross-section (v = Q/A). Between section i and section i + 1 the flow loses pressure Δp_loss = K·ρ·v_i²/2, where v_i is the speed in the upstream section i; otherwise the Bernoulli equation holds: p + ρv²/2 + ρgz is conserved. Use g = 9.8 m/s². The absolute pressure in section 1 is 265 kPa.

Find the absolute pressure in section 6, in kPa, with 4 significant figures.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `338.292` (`num (rel_tol=0.002)`)

#### 5. `ladder_v2_rung_2/geometric_optics` — Image formation in a thin-lens system

**Domain:** `geometric_optics` · **Source:** own generator (answer computed by code) · **Generator:** `r2_thin_lenses` (`number of lenses N=120`, seed `2500`) · **Selection:** mean 15215 tok, CV 0.223, correct 5/5

```text
A coaxial optical system consists of 120 thin lenses in air, numbered 1 to 120 in the direction of light propagation (left to right). A point object is on the axis 30 cm to the left of lens 1.

lens 1: f = 42 cm; distance from lens 1 to lens 2: 30 cm
lens 2: f = 60 cm; distance from lens 2 to lens 3: 22 cm
lens 3: f = -43 cm; distance from lens 3 to lens 4: 49 cm
lens 4: f = 54 cm; distance from lens 4 to lens 5: 36 cm
lens 5: f = 27 cm; distance from lens 5 to lens 6: 5 cm
lens 6: f = -26 cm; distance from lens 6 to lens 7: 15 cm
lens 7: f = -10 cm; distance from lens 7 to lens 8: 6 cm
lens 8: f = 58 cm; distance from lens 8 to lens 9: 42 cm
lens 9: f = -37 cm; distance from lens 9 to lens 10: 43 cm
lens 10: f = 36 cm; distance from lens 10 to lens 11: 7 cm
lens 11: f = 36 cm; distance from lens 11 to lens 12: 28 cm
lens 12: f = 9 cm; distance from lens 12 to lens 13: 12 cm
lens 13: f = -60 cm; distance from lens 13 to lens 14: 33 cm
lens 14: f = 34 cm; distance from lens 14 to lens 15: 14 cm
lens 15: f = -27 cm; distance from lens 15 to lens 16: 32 cm
lens 16: f = 43 cm; distance from lens 16 to lens 17: 41 cm
lens 17: f = -18 cm; distance from lens 17 to lens 18: 14 cm
lens 18: f = 28 cm; distance from lens 18 to lens 19: 26 cm
lens 19: f = -34 cm; distance from lens 19 to lens 20: 12 cm
lens 20: f = 57 cm; distance from lens 20 to lens 21: 39 cm
lens 21: f = 50 cm; distance from lens 21 to lens 22: 12 cm
lens 22: f = -54 cm; distance from lens 22 to lens 23: 31 cm
lens 23: f = 12 cm; distance from lens 23 to lens 24: 45 cm
lens 24: f = 34 cm; distance from lens 24 to lens 25: 38 cm
lens 25: f = -32 cm; distance from lens 25 to lens 26: 44 cm
lens 26: f = 27 cm; distance from lens 26 to lens 27: 15 cm
lens 27: f = -12 cm; distance from lens 27 to lens 28: 7 cm
lens 28: f = 60 cm; distance from lens 28 to lens 29: 14 cm
lens 29: f = 49 cm; distance from lens 29 to lens 30: 48 cm
lens 30: f = -30 cm; distance from lens 30 to lens 31: 11 cm
lens 31: f = 43 cm; distance from lens 31 to lens 32: 9 cm
lens 32: f = 44 cm; distance from lens 32 to lens 33: 34 cm
lens 33: f = 9 cm; distance from lens 33 to lens 34: 14 cm
lens 34: f = 48 cm; distance from lens 34 to lens 35: 18 cm
lens 35: f = -57 cm; distance from lens 35 to lens 36: 38 cm
lens 36: f = 38 cm; distance from lens 36 to lens 37: 10 cm
lens 37: f = -22 cm; distance from lens 37 to lens 38: 41 cm
lens 38: f = 37 cm; distance from lens 38 to lens 39: 17 cm
lens 39: f = -38 cm; distance from lens 39 to lens 40: 18 cm
lens 40: f = -12 cm; distance from lens 40 to lens 41: 6 cm
lens 41: f = 34 cm; distance from lens 41 to lens 42: 30 cm
lens 42: f = 32 cm; distance from lens 42 to lens 43: 12 cm
lens 43: f = -26 cm; distance from lens 43 to lens 44: 36 cm
lens 44: f = -33 cm; distance from lens 44 to lens 45: 26 cm
lens 45: f = -50 cm; distance from lens 45 to lens 46: 17 cm
lens 46: f = 30 cm; distance from lens 46 to lens 47: 50 cm
lens 47: f = -30 cm; distance from lens 47 to lens 48: 11 cm
lens 48: f = 28 cm; distance from lens 48 to lens 49: 19 cm
lens 49: f = -50 cm; distance from lens 49 to lens 50: 43 cm
lens 50: f = 42 cm; distance from lens 50 to lens 51: 35 cm
lens 51: f = 58 cm; distance from lens 51 to lens 52: 30 cm
lens 52: f = 24 cm; distance from lens 52 to lens 53: 44 cm
lens 53: f = 22 cm; distance from lens 53 to lens 54: 8 cm
lens 54: f = 5 cm; distance from lens 54 to lens 55: 45 cm
lens 55: f = 26 cm; distance from lens 55 to lens 56: 20 cm
lens 56: f = -29 cm; distance from lens 56 to lens 57: 32 cm
lens 57: f = -18 cm; distance from lens 57 to lens 58: 7 cm
lens 58: f = 44 cm; distance from lens 58 to lens 59: 20 cm
lens 59: f = 32 cm; distance from lens 59 to lens 60: 13 cm
lens 60: f = -34 cm; distance from lens 60 to lens 61: 48 cm
lens 61: f = -30 cm; distance from lens 61 to lens 62: 33 cm
lens 62: f = 29 cm; distance from lens 62 to lens 63: 26 cm
lens 63: f = -16 cm; distance from lens 63 to lens 64: 8 cm
lens 64: f = 20 cm; distance from lens 64 to lens 65: 8 cm
lens 65: f = 32 cm; distance from lens 65 to lens 66: 35 cm
lens 66: f = 38 cm; distance from lens 66 to lens 67: 17 cm
lens 67: f = 30 cm; distance from lens 67 to lens 68: 46 cm
lens 68: f = 30 cm; distance from lens 68 to lens 69: 46 cm
lens 69: f = -34 cm; distance from lens 69 to lens 70: 11 cm
lens 70: f = 21 cm; distance from lens 70 to lens 71: 6 cm
lens 71: f = -39 cm; distance from lens 71 to lens 72: 22 cm
lens 72: f = 20 cm; distance from lens 72 to lens 73: 20 cm
lens 73: f = 20 cm; distance from lens 73 to lens 74: 15 cm
lens 74: f = 22 cm; distance from lens 74 to lens 75: 48 cm
lens 75: f = 35 cm; distance from lens 75 to lens 76: 26 cm
lens 76: f = 44 cm; distance from lens 76 to lens 77: 32 cm
lens 77: f = 60 cm; distance from lens 77 to lens 78: 21 cm
lens 78: f = 22 cm; distance from lens 78 to lens 79: 34 cm
lens 79: f = 32 cm; distance from lens 79 to lens 80: 50 cm
lens 80: f = 17 cm; distance from lens 80 to lens 81: 11 cm
lens 81: f = -46 cm; distance from lens 81 to lens 82: 39 cm
lens 82: f = -6 cm; distance from lens 82 to lens 83: 50 cm
lens 83: f = 46 cm; distance from lens 83 to lens 84: 26 cm
lens 84: f = -22 cm; distance from lens 84 to lens 85: 49 cm
lens 85: f = 41 cm; distance from lens 85 to lens 86: 34 cm
lens 86: f = -12 cm; distance from lens 86 to lens 87: 35 cm
lens 87: f = 34 cm; distance from lens 87 to lens 88: 10 cm
lens 88: f = -46 cm; distance from lens 88 to lens 89: 16 cm
lens 89: f = 27 cm; distance from lens 89 to lens 90: 47 cm
lens 90: f = 10 cm; distance from lens 90 to lens 91: 22 cm
lens 91: f = -44 cm; distance from lens 91 to lens 92: 50 cm
lens 92: f = 46 cm; distance from lens 92 to lens 93: 48 cm
lens 93: f = -14 cm; distance from lens 93 to lens 94: 23 cm
lens 94: f = 40 cm; distance from lens 94 to lens 95: 29 cm
lens 95: f = 50 cm; distance from lens 95 to lens 96: 21 cm
lens 96: f = -10 cm; distance from lens 96 to lens 97: 15 cm
lens 97: f = 50 cm; distance from lens 97 to lens 98: 22 cm
lens 98: f = -12 cm; distance from lens 98 to lens 99: 8 cm
lens 99: f = 16 cm; distance from lens 99 to lens 100: 28 cm
lens 100: f = 30 cm; distance from lens 100 to lens 101: 36 cm
lens 101: f = -48 cm; distance from lens 101 to lens 102: 38 cm
lens 102: f = 21 cm; distance from lens 102 to lens 103: 39 cm
lens 103: f = -18 cm; distance from lens 103 to lens 104: 34 cm
lens 104: f = 30 cm; distance from lens 104 to lens 105: 10 cm
lens 105: f = -55 cm; distance from lens 105 to lens 106: 33 cm
lens 106: f = 22 cm; distance from lens 106 to lens 107: 41 cm
lens 107: f = 60 cm; distance from lens 107 to lens 108: 46 cm
lens 108: f = -33 cm; distance from lens 108 to lens 109: 16 cm
lens 109: f = -38 cm; distance from lens 109 to lens 110: 5 cm
lens 110: f = -40 cm; distance from lens 110 to lens 111: 23 cm
lens 111: f = 19 cm; distance from lens 111 to lens 112: 29 cm
lens 112: f = -10 cm; distance from lens 112 to lens 113: 50 cm
lens 113: f = 24 cm; distance from lens 113 to lens 114: 7 cm
lens 114: f = -10 cm; distance from lens 114 to lens 115: 48 cm
lens 115: f = 6 cm; distance from lens 115 to lens 116: 47 cm
lens 116: f = 46 cm; distance from lens 116 to lens 117: 19 cm
lens 117: f = 40 cm; distance from lens 117 to lens 118: 16 cm
lens 118: f = 33 cm; distance from lens 118 to lens 119: 15 cm
lens 119: f = -10 cm; distance from lens 119 to lens 120: 13 cm
lens 120: f = 44 cm

Sign convention: for every lens use 1/s + 1/s' = 1/f, with f > 0 for a converging and f < 0 for a diverging lens; s is the object distance, positive when the object is to the left of the lens (real object) and negative when it is to the right of the lens (virtual object, i.e. the light arrives converging toward a point behind the lens); s' is the image distance, positive when the image is to the right of the lens (real) and negative when it is to the left (virtual). The image formed by each lens is the object for the next lens (if that image lies beyond the next lens, it is a virtual object for it); ignore apertures and aberrations.

Find the position of the final image formed by lens 120: its signed distance from lens 120 in cm (positive if it is to the right of lens 120, negative if to the left). Give the exact value as an integer or a reduced fraction.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `28` (`num (rel_tol=0)`)

#### 6. `ladder_v2_rung_2/mechanics_friction` — Block on a track with friction

**Domain:** `mechanics_friction` · **Source:** own generator (answer computed by code) · **Generator:** `r2_friction_track` (`number of segments N=19`, seed `2502`) · **Selection:** mean 18215 tok, CV 0.151, correct 5/5

```text
A small block starts at the beginning of segment 1 with speed 9 m/s and slides along a track made of 19 consecutive straight segments (in the direction of motion):
1. downhill incline at 26° to the horizontal, length 9.0 m (measured along the surface), kinetic friction coefficient μ = 0.17
2. horizontal, length 8.8 m (measured along the surface), kinetic friction coefficient μ = 0.30
3. uphill incline at 31° to the horizontal, length 5.3 m (measured along the surface), kinetic friction coefficient μ = 0.07
4. downhill incline at 28° to the horizontal, length 2.3 m (measured along the surface), kinetic friction coefficient μ = 0.21
5. downhill incline at 25° to the horizontal, length 4.9 m (measured along the surface), kinetic friction coefficient μ = 0.24
6. uphill incline at 15° to the horizontal, length 3.5 m (measured along the surface), kinetic friction coefficient μ = 0.16
7. downhill incline at 34° to the horizontal, length 2.4 m (measured along the surface), kinetic friction coefficient μ = 0.37
8. downhill incline at 21° to the horizontal, length 11.4 m (measured along the surface), kinetic friction coefficient μ = 0.21
9. horizontal, length 2.7 m (measured along the surface), kinetic friction coefficient μ = 0.25
10. horizontal, length 4.4 m (measured along the surface), kinetic friction coefficient μ = 0.13
11. downhill incline at 28° to the horizontal, length 10.0 m (measured along the surface), kinetic friction coefficient μ = 0.10
12. uphill incline at 28° to the horizontal, length 7.8 m (measured along the surface), kinetic friction coefficient μ = 0.12
13. downhill incline at 29° to the horizontal, length 7.1 m (measured along the surface), kinetic friction coefficient μ = 0.20
14. horizontal, length 7.9 m (measured along the surface), kinetic friction coefficient μ = 0.31
15. horizontal, length 1.0 m (measured along the surface), kinetic friction coefficient μ = 0.34
16. downhill incline at 12° to the horizontal, length 7.9 m (measured along the surface), kinetic friction coefficient μ = 0.10
17. downhill incline at 32° to the horizontal, length 8.9 m (measured along the surface), kinetic friction coefficient μ = 0.23
18. downhill incline at 12° to the horizontal, length 9.5 m (measured along the surface), kinetic friction coefficient μ = 0.32
19. downhill incline at 6° to the horizontal, length 7.6 m (measured along the surface), kinetic friction coefficient μ = 0.12

"Uphill" means the block moves up the incline, "downhill" means it moves down. The block stays in contact with the surface, passes every junction without any loss of speed, and there is no air resistance. Use g = 9.8 m/s². It is guaranteed that the block never stops on the track.

Find the speed of the block at the end of the last segment, in m/s, with 4 significant figures.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `8.75385` (`num (rel_tol=0.002)`)

#### 7. `ladder_v2_rung_2/quantum_mechanics` — Number of states in a cubic box

**Domain:** `quantum_mechanics` · **Source:** own generator (answer computed by code) · **Generator:** `r2_box_states` (`energy bound E_max in units of E1 (actual value p minus 0..9)=430`, seed `2502`) · **Selection:** mean 18691 tok, CV 0.145, correct 5/5

```text
A particle is confined in a cubic box with impenetrable walls. Its energy levels are E = (n_x² + n_y² + n_z²)·E1, where n_x, n_y, n_z = 1, 2, 3, … are positive integers and E1 = h²/(8mL²). Every ordered triple (n_x, n_y, n_z) is a distinct quantum state (ignore spin); for example, (1, 1, 2), (1, 2, 1) and (2, 1, 1) are three different states.

How many quantum states have energy E ≤ 421·E1? Give the count as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `4052` (`num (rel_tol=0)`)

#### 8. `ladder_v2_rung_2/rigid_body` — Moment of inertia of a composite body

**Domain:** `rigid_body` · **Source:** own generator (answer computed by code) · **Generator:** `r2_composite_inertia` (`number of parts N=52`, seed `2502`) · **Selection:** mean 16810 tok, CV 0.131, correct 5/5

```text
A rigid flat body lies in the xy-plane (coordinates in metres) and consists of the following 52 parts (parts may overlap; they are all rigidly joined):
1. thin uniform ring (hoop) of mass 9 kg and radius 2 m, centre at (5, -3)
2. thin uniform rod of mass 1 kg with ends at (-3, -4) and (2, -1)
3. point mass 3 kg at (-4, 1)
4. thin uniform ring (hoop) of mass 2 kg and radius 2 m, centre at (-5, -2)
5. thin uniform rod of mass 3 kg with ends at (-1, -1) and (1, 1)
6. thin uniform ring (hoop) of mass 5 kg and radius 1 m, centre at (2, 5)
7. thin uniform rectangular plate of mass 2 kg, 4 m × 1 m (sides parallel to the x and y axes), centre at (-5, 4)
8. thin uniform ring (hoop) of mass 6 kg and radius 3 m, centre at (3, 5)
9. thin uniform rectangular plate of mass 1 kg, 3 m × 3 m (sides parallel to the x and y axes), centre at (-2, 3)
10. thin uniform rectangular plate of mass 1 kg, 2 m × 1 m (sides parallel to the x and y axes), centre at (2, -3)
11. thin uniform rod of mass 2 kg with ends at (-4, 5) and (3, 2)
12. thin uniform rectangular plate of mass 2 kg, 3 m × 2 m (sides parallel to the x and y axes), centre at (1, 2)
13. thin uniform rod of mass 2 kg with ends at (-2, -3) and (2, 3)
14. point mass 4 kg at (3, 5)
15. thin uniform rod of mass 3 kg with ends at (3, 2) and (-5, 4)
16. thin uniform rod of mass 1 kg with ends at (5, 1) and (0, 0)
17. thin uniform ring (hoop) of mass 4 kg and radius 2 m, centre at (0, 3)
18. thin uniform rectangular plate of mass 7 kg, 2 m × 2 m (sides parallel to the x and y axes), centre at (-1, -5)
19. point mass 1 kg at (2, -5)
20. point mass 5 kg at (-3, 2)
21. thin uniform rectangular plate of mass 7 kg, 2 m × 1 m (sides parallel to the x and y axes), centre at (4, -2)
22. thin uniform rectangular plate of mass 3 kg, 2 m × 4 m (sides parallel to the x and y axes), centre at (5, 5)
23. point mass 1 kg at (-2, 4)
24. uniform solid disk of mass 8 kg and radius 1 m, centre at (2, 5)
25. uniform solid disk of mass 2 kg and radius 2 m, centre at (-3, 1)
26. thin uniform ring (hoop) of mass 8 kg and radius 3 m, centre at (-4, 2)
27. thin uniform rectangular plate of mass 6 kg, 1 m × 2 m (sides parallel to the x and y axes), centre at (5, -5)
28. thin uniform rod of mass 2 kg with ends at (0, 5) and (-5, 1)
29. thin uniform rectangular plate of mass 3 kg, 2 m × 4 m (sides parallel to the x and y axes), centre at (-1, -4)
30. uniform solid disk of mass 6 kg and radius 3 m, centre at (3, 1)
31. thin uniform rod of mass 1 kg with ends at (1, -2) and (3, -4)
32. thin uniform ring (hoop) of mass 1 kg and radius 2 m, centre at (-4, 5)
33. point mass 5 kg at (-5, 1)
34. thin uniform rod of mass 5 kg with ends at (2, -5) and (-5, 4)
35. thin uniform rectangular plate of mass 9 kg, 2 m × 3 m (sides parallel to the x and y axes), centre at (-4, 2)
36. thin uniform rod of mass 9 kg with ends at (-4, -5) and (-2, -1)
37. thin uniform rod of mass 7 kg with ends at (-2, -2) and (4, 1)
38. uniform solid disk of mass 2 kg and radius 1 m, centre at (-2, 2)
39. thin uniform rod of mass 5 kg with ends at (3, -1) and (2, 4)
40. thin uniform rectangular plate of mass 5 kg, 2 m × 4 m (sides parallel to the x and y axes), centre at (-2, 3)
41. uniform solid disk of mass 3 kg and radius 3 m, centre at (-1, 4)
42. point mass 8 kg at (-1, -5)
43. point mass 9 kg at (-2, 2)
44. thin uniform rectangular plate of mass 3 kg, 1 m × 2 m (sides parallel to the x and y axes), centre at (2, 5)
45. point mass 9 kg at (1, 1)
46. thin uniform rectangular plate of mass 6 kg, 2 m × 3 m (sides parallel to the x and y axes), centre at (-4, -2)
47. thin uniform ring (hoop) of mass 9 kg and radius 2 m, centre at (0, 5)
48. uniform solid disk of mass 9 kg and radius 2 m, centre at (5, -3)
49. point mass 3 kg at (4, 0)
50. thin uniform rectangular plate of mass 1 kg, 1 m × 1 m (sides parallel to the x and y axes), centre at (1, 3)
51. thin uniform rectangular plate of mass 7 kg, 3 m × 1 m (sides parallel to the x and y axes), centre at (3, -4)
52. uniform solid disk of mass 3 kg and radius 3 m, centre at (-4, 5)

Find the moment of inertia of the whole body about the axis perpendicular to the xy-plane through the point (2, 2). Use the standard results about an axis through the centre of mass and perpendicular to the plane: thin rod mL²/12, solid disk mR²/2, thin ring mR², rectangular plate m(a² + b²)/12, together with the parallel-axis theorem. Give the exact value in kg·m² as a reduced fraction p/q (or an integer).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `38713/6` (`num (rel_tol=0)`)

#### 9. `ladder_v2_rung_2/special_relativity` — Relativistic velocity addition

**Domain:** `special_relativity` · **Source:** own generator (answer computed by code) · **Generator:** `r2_velocity_addition` (`number of frames N=60`, seed `2502`) · **Selection:** mean 16034 tok, CV 0.209, correct 4/5

```text
Inertial frames S0, S1, …, S60 have parallel axes and move along their common x-axis. The velocity of each frame relative to the previous one is given in units of c (positive = along +x):
S1 relative to S0: 5/7
S2 relative to S1: -1/7
S3 relative to S2: 3/11
S4 relative to S3: 1/4
S5 relative to S4: 1/9
S6 relative to S5: 1/9
S7 relative to S6: 2/5
S8 relative to S7: 1/7
S9 relative to S8: -1/7
S10 relative to S9: -1/4
S11 relative to S10: 1/3
S12 relative to S11: -2/5
S13 relative to S12: 1/3
S14 relative to S13: -5/13
S15 relative to S14: 1/5
S16 relative to S15: -3/5
S17 relative to S16: 3/11
S18 relative to S17: -3/5
S19 relative to S18: -1/2
S20 relative to S19: 2/5
S21 relative to S20: 1/11
S22 relative to S21: 1/9
S23 relative to S22: 1/11
S24 relative to S23: -3/7
S25 relative to S24: 2/3
S26 relative to S25: -2/3
S27 relative to S26: -3/5
S28 relative to S27: 1/3
S29 relative to S28: -1/4
S30 relative to S29: -1/9
S31 relative to S30: 1/9
S32 relative to S31: 1/2
S33 relative to S32: 1/3
S34 relative to S33: 1/3
S35 relative to S34: -1/3
S36 relative to S35: -1/3
S37 relative to S36: -1/6
S38 relative to S37: 3/7
S39 relative to S38: 1/7
S40 relative to S39: -3/11
S41 relative to S40: -2/5
S42 relative to S41: 1/11
S43 relative to S42: 1/3
S44 relative to S43: 1/2
S45 relative to S44: -1/2
S46 relative to S45: 1/2
S47 relative to S46: -3/11
S48 relative to S47: -1/7
S49 relative to S48: 5/13
S50 relative to S49: -1/2
S51 relative to S50: 5/7
S52 relative to S51: -1/5
S53 relative to S52: -2/3
S54 relative to S53: 1/7
S55 relative to S54: 1/7
S56 relative to S55: 5/13
S57 relative to S56: 3/7
S58 relative to S57: -1/7
S59 relative to S58: -1/2
S60 relative to S59: 1/4

Using special relativity, find the velocity of frame S60 relative to S0, in units of c. Give the exact value as a reduced fraction p/q with its sign.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `3197/4093` (`num (rel_tol=0)`)

#### 10. `ladder_v2_rung_2/waves_acoustics` — Doppler effect

**Domain:** `waves_acoustics` · **Source:** own generator (answer computed by code) · **Generator:** `r2_doppler_cases` (`number of cases K=47`, seed `2500`) · **Selection:** mean 18293 tok, CV 0.174, correct 5/5

```text
Sound travels in still air at 343 m/s. In each of the following 47 independent situations all motion is along the straight line joining the source, the observer and (if present) the reflector, all speeds are constant, and any reflector re-emits the sound it receives as a moving source.
1. a source emitting 267 Hz moves at 33 m/s away from a stationary observer; frequency heard by the observer.
2. an observer moves at 89 m/s away from a stationary source emitting 1847 Hz; frequency heard by the observer.
3. a source emitting 731 Hz moves at 32 m/s away from a stationary observer; frequency heard by the observer.
4. a source emitting 1681 Hz moves at 6 m/s toward the observer, and the observer moves at 34 m/s toward the source; frequency heard by the observer.
5. a source emitting 587 Hz moves at 58 m/s away from a stationary observer; frequency heard by the observer.
6. an observer moves at 15 m/s away from a stationary source emitting 818 Hz; frequency heard by the observer.
7. a source emitting 309 Hz moves at 61 m/s away from the observer, and the observer moves at 62 m/s away from the source; frequency heard by the observer.
8. a source emitting 1367 Hz moves at 35 m/s toward a stationary observer; frequency heard by the observer.
9. an observer moves at 45 m/s toward a stationary source emitting 1622 Hz; frequency heard by the observer.
10. a source emitting 1178 Hz moves at 25 m/s toward the observer, and the observer moves at 90 m/s toward the source; frequency heard by the observer.
11. a source emitting 1888 Hz moves at 81 m/s away from a stationary observer; frequency heard by the observer.
12. a stationary source emitting 920 Hz sends sound to a large flat reflector that moves at 17 m/s away from the source; frequency of the reflected sound received back at the source.
13. a source emitting 822 Hz moves at 81 m/s away from the observer, and the observer moves at 22 m/s away from the source; frequency heard by the observer.
14. a source emitting 1381 Hz moves at 54 m/s away from the observer, and the observer moves at 60 m/s away from the source; frequency heard by the observer.
15. an observer moves at 29 m/s toward a stationary source emitting 1855 Hz; frequency heard by the observer.
16. a source emitting 1715 Hz moves at 87 m/s toward the observer, and the observer moves at 44 m/s away from the source; frequency heard by the observer.
17. a source emitting 1118 Hz moves at 71 m/s toward a stationary observer; frequency heard by the observer.
18. a source emitting 288 Hz moves at 82 m/s away from the observer, and the observer moves at 21 m/s toward the source; frequency heard by the observer.
19. a source emitting 484 Hz moves at 87 m/s away from the observer, and the observer moves at 17 m/s away from the source; frequency heard by the observer.
20. a source emitting 1507 Hz moves at 52 m/s away from a stationary observer; frequency heard by the observer.
21. a source emitting 898 Hz moves at 27 m/s toward the observer, and the observer moves at 23 m/s away from the source; frequency heard by the observer.
22. a stationary source emitting 997 Hz sends sound to a large flat reflector that moves at 59 m/s away from the source; frequency of the reflected sound received back at the source.
23. a source emitting 1160 Hz moves at 71 m/s away from the observer, and the observer moves at 43 m/s toward the source; frequency heard by the observer.
24. a source emitting 212 Hz moves at 84 m/s away from a stationary observer; frequency heard by the observer.
25. a source emitting 1040 Hz moves at 33 m/s away from a stationary observer; frequency heard by the observer.
26. a source emitting 1024 Hz moves at 66 m/s away from a stationary observer; frequency heard by the observer.
27. a stationary source emitting 1517 Hz sends sound to a large flat reflector that moves at 32 m/s toward the source; frequency of the reflected sound received back at the source.
28. a source emitting 264 Hz moves at 36 m/s away from the observer, and the observer moves at 31 m/s toward the source; frequency heard by the observer.
29. a stationary source emitting 812 Hz sends sound to a large flat reflector that moves at 78 m/s toward the source; frequency of the reflected sound received back at the source.
30. a source emitting 1817 Hz moves at 42 m/s away from the observer, and the observer moves at 19 m/s toward the source; frequency heard by the observer.
31. a source emitting 1927 Hz moves at 39 m/s toward the observer, and the observer moves at 20 m/s away from the source; frequency heard by the observer.
32. a stationary source emitting 1434 Hz sends sound to a large flat reflector that moves at 69 m/s toward the source; frequency of the reflected sound received back at the source.
33. a source emitting 1631 Hz moves at 66 m/s toward a stationary observer; frequency heard by the observer.
34. an observer moves at 76 m/s toward a stationary source emitting 963 Hz; frequency heard by the observer.
35. a stationary source emitting 761 Hz sends sound to a large flat reflector that moves at 80 m/s toward the source; frequency of the reflected sound received back at the source.
36. an observer moves at 20 m/s toward a stationary source emitting 462 Hz; frequency heard by the observer.
37. an observer moves at 40 m/s away from a stationary source emitting 1766 Hz; frequency heard by the observer.
38. a stationary source emitting 549 Hz sends sound to a large flat reflector that moves at 17 m/s toward the source; frequency of the reflected sound received back at the source.
39. a source emitting 1783 Hz moves at 30 m/s toward a stationary observer; frequency heard by the observer.
40. a source emitting 1001 Hz moves at 75 m/s toward a stationary observer; frequency heard by the observer.
41. a source emitting 410 Hz moves at 8 m/s away from the observer, and the observer moves at 76 m/s toward the source; frequency heard by the observer.
42. a stationary source emitting 412 Hz sends sound to a large flat reflector that moves at 6 m/s away from the source; frequency of the reflected sound received back at the source.
43. a stationary source emitting 1738 Hz sends sound to a large flat reflector that moves at 24 m/s away from the source; frequency of the reflected sound received back at the source.
44. a stationary source emitting 965 Hz sends sound to a large flat reflector that moves at 68 m/s away from the source; frequency of the reflected sound received back at the source.
45. a stationary source emitting 1348 Hz sends sound to a large flat reflector that moves at 41 m/s toward the source; frequency of the reflected sound received back at the source.
46. a source emitting 1679 Hz moves at 78 m/s toward the observer, and the observer moves at 67 m/s away from the source; frequency heard by the observer.
47. a source emitting 388 Hz moves at 41 m/s toward the observer, and the observer moves at 8 m/s toward the source; frequency heard by the observer.

Give the 47 requested frequencies in Hz, each with 4 significant figures, in the order listed, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `243.566,1367.75,668.621,1880.53,502.097,782.227,214.923,1522.34,1834.8,1604.01,1527.32,833.111,622.316,984.441,2011.84,2003.07,1409.83,246.664,366.94,1308.61,909.367,704.348,1081.55,170.295,948.723,858.758,1829.18,260.517,1290.01,1708.45,2047.44,2156.23,2019.61,1176.38,1223.97,488.939,1560.05,606.258,1953.89,1281.13,489.43,397.834,1510.69,645.681,1714.01,1748.69,450.954` (`list (rel_tol=0.002)`)

</details>

### Rung 3 — Linear algebra types (`bench/ladder/set_v2/rung_3.jsonl`)

| # | ID | Domain | Title | Source | Check | Reference Answer |
|---:|---|---|---|---|---|---|
| 1 | `ladder_v2_rung_3/basis_coordinates` | `basis_coordinates` | Coordinates in a new basis *(Prelude for Paper Set 2 (Single field))* | own generator (answer computed by code) | `list (rel_tol=0)` | `-4, 2, -3, 1, -1, -2, -2, 1, 2, -2, -3, 2, 3, 2, -1, 2, 3...` |
| 2 | `ladder_v2_rung_3/change_of_basis` | `change_of_basis` | Operator matrix in a new basis | own generator (answer computed by code) | `list (rel_tol=0)` | `-1, -2, -2, -6, 3, 2, 12, 8, 25, 27, 6, 11, -16, -9, -25,...` |
| 3 | `ladder_v2_rung_3/gram_determinant` | `gram_determinant` | Gram determinant | own generator (answer computed by code) | `num (rel_tol=0)` | `2800` |
| 4 | `ladder_v2_rung_3/least_squares` | `least_squares` | Least-squares method | own generator (answer computed by code) | `list (rel_tol=0)` | `-57/11, -221/22, -17/22, 67/11, 45/11, 57/22` |
| 5 | `ladder_v2_rung_3/linear_system` | `linear_system` | Solving a system of linear equations | own generator (answer computed by code) | `list (rel_tol=0)` | `3, -47, -21, 22, 9/2, -8, 13, -3, 6, -10` |
| 6 | `ladder_v2_rung_3/product_trace` | `product_trace` | Trace of a matrix chain product | own generator (answer computed by code) | `num (rel_tol=0)` | `102` |
| 7 | `ladder_v2_rung_3/projection` | `projection` | Orthogonal projection onto a subspace | own generator (answer computed by code) | `list (rel_tol=0)` | `-14/15, -46/15, 71/15, 34/15, -2, 11/5, -1/15, -4/15` |
| 8 | `ladder_v2_rung_3/qr` | `qr` | QR decomposition | own generator (answer computed by code) | `list (rel_tol=0)` | `7, 33/7, 56/11, 25/21, 17/50, 1/17` |
| 9 | `ladder_v2_rung_3/rank` | `rank` | Matrix rank and pivot columns | own generator (answer computed by code) | `list (rel_tol=0)` | `6, 1, 3, 7, 8, 10, 11` |
| 10 | `ladder_v2_rung_3/rref` | `rref` | Reduced row echelon form | own generator (answer computed by code) | `list (rel_tol=0)` | `1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, -2, 0, 0, 0, 0,...` |

<details>
<summary>Full problem statements (10 tasks)</summary>

#### 1. `ladder_v2_rung_3/basis_coordinates` — Coordinates in a new basis

**Domain:** `basis_coordinates` · **Source:** own generator (answer computed by code) · **Generator:** `r3_coords` (`dimension n=9`, seed `3501`) · **Selection:** mean 17731 tok, CV 0.119, correct 5/5

```text
The vectors

b1 = (1, -1, -1, 1, 1, -1, 1, -1, 1)
b2 = (-1, 2, 0, -2, 0, 0, 0, 2, -2)
b3 = (-1, 2, 1, -3, 1, -1, -1, 1, -1)
b4 = (-1, 0, 2, 1, -3, 1, -3, 0, -1)
b5 = (-1, 2, -1, -1, 0, 1, 0, 4, -3)
b6 = (0, 1, -2, 1, 0, 0, 1, 4, -2)
b7 = (1, -2, 1, 2, 1, -1, -1, 0, 4)
b8 = (1, -2, -1, 4, -1, -1, -2, 0, 0)
b9 = (-1, 0, 1, 2, -5, 1, -1, 1, -2)

form a basis of R^9. Find the coordinates of the vectors

v = (-6, 0, 7, 5, -23, 10, -8, -5, -11)
w = (2, -7, 6, 8, 5, -3, -19, -1, 9)

in this basis, i.e. the numbers c_1, …, c_9 with v = c_1·b1 + … + c_9·b9, and likewise for w. Give the 9 coordinates of v followed by the 9 coordinates of w as one comma-separated list of exact numbers (integers or exact fractions a/b where needed).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-4, 2, -3, 1, -1, -2, -2, 1, 2, -2, -3, 2, 3, 2, -1, 2, 3, -3` (`list (rel_tol=0)`)

#### 2. `ladder_v2_rung_3/change_of_basis` — Operator matrix in a new basis

**Domain:** `change_of_basis` · **Source:** own generator (answer computed by code) · **Generator:** `r3_change_basis` (`matrix size n=6`, seed `3000`) · **Selection:** mean 16575 tok, CV 0.195, correct 8/8

```text
A linear operator on R^6 has the matrix A in the standard basis. The columns of the matrix B form a new basis (det B = ±1).

A =
[  3   0   0   3  -2  -3 ]
[ -1   0   0  -4  -2   0 ]
[  3   0   0  -1   4   0 ]
[  0   4   0   0   2   0 ]
[  0   4   4   0  -2  -3 ]
[  0   0   1   0   0   1 ]

B =
[  1   0   1   1   1   1 ]
[  1   1   2   2   0   0 ]
[ -1  -1  -3  -2  -1  -1 ]
[  1   0   2   2   1   2 ]
[  1   1   3   3   1   1 ]
[ -1  -1  -1  -1   0   0 ]

Find the matrix of the operator in the new basis, C = B⁻¹·A·B. Give all 36 entries of C row by row (first row left to right, then the second row, and so on) as one comma-separated list of integers.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-1, -2, -2, -6, 3, 2, 12, 8, 25, 27, 6, 11, -16, -9, -25, -28, -8, -11, 7, 5, 6, 10, 0, -1, 9, -2, 0, 4, 3, 10, 8, 9, 27, 26, 6, 7` (`list (rel_tol=0)`)

#### 3. `ladder_v2_rung_3/gram_determinant` — Gram determinant

**Domain:** `gram_determinant` · **Source:** own generator (answer computed by code) · **Generator:** `r3_gram_det` (`number of vectors k (in R^(k+1))=6`, seed `3501`) · **Selection:** mean 16633 tok, CV 0.103, correct 5/5

```text
Consider the following 6 vectors in R^7:

v1 = (-1, 0, -1, 1, -1, -1, 0)
v2 = (0, 0, 2, 1, 0, -2, 1)
v3 = (0, 0, 1, 2, 0, -1, 0)
v4 = (2, -1, 0, 0, 1, 0, 1)
v5 = (1, 0, 0, -2, 0, 1, 1)
v6 = (2, 2, -2, 0, 2, 2, 0)

Compute the Gram determinant det(G), where G is the 6×6 matrix of pairwise dot products G_ij = v_i·v_j (this is the squared 6-dimensional volume of the parallelotope spanned by the vectors). Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `2800` (`num (rel_tol=0)`)

#### 4. `ladder_v2_rung_3/least_squares` — Least-squares method

**Domain:** `least_squares` · **Source:** own generator (answer computed by code) · **Generator:** `r3_least_squares` (`number of unknowns n (n+2 equations)=6`, seed `3501`) · **Selection:** mean 18136 tok, CV 0.114, correct 5/5

```text
Consider the overdetermined linear system A x = b with the following 8×6 integer matrix A (its columns are linearly independent) and vector b.

A =
[ -1   0  -1  -3   2   1 ]
[ -1  -1   0  -2   2  -3 ]
[  0  -1   1  -1   1  -1 ]
[  1   0   1   2  -2   1 ]
[  1   0   1   3  -2   0 ]
[  0  -1   0  -1   1  -2 ]
[  1   0   0   1  -1   0 ]
[ -1   0   0  -1   0   1 ]

b (as a column) =
[ -1 ]
[  4 ]
[  4 ]
[  2 ]
[  4 ]
[  3 ]
[ -4 ]
[  1 ]

Find the least-squares solution x, i.e. the vector minimising ‖A x − b‖² (Euclidean norm). Give x_1, …, x_n as one comma-separated list of exact numbers (integers or exact fractions a/b where needed).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-57/11, -221/22, -17/22, 67/11, 45/11, 57/22` (`list (rel_tol=0)`)

#### 5. `ladder_v2_rung_3/linear_system` — Solving a system of linear equations

**Domain:** `linear_system` · **Source:** own generator (answer computed by code) · **Generator:** `r3_solve` (`matrix size n=10`, seed `3000`) · **Selection:** mean 17960 tok, CV 0.138, correct 5/5

```text
Consider the following 10×10 integer matrix A and vector b.

A =
[  -1   -2    1   -2    0   -2   -2    1    2    2 ]
[   0   -1   -1   -1    0    0   -2    2    2    2 ]
[   0   -2   -1   -2    2   -1   -6    4    5    2 ]
[  -2   -4    1   -5   -2   -2   -1    2    2    6 ]
[  -2   -2    5   -2    0   -5   -3   -3    2   -3 ]
[  -1   -3   -1   -4    0    1    2    2   -1    8 ]
[   2    4    0    5    8    0   -2    1   -2   -7 ]
[   0   -2    0   -2    2   -3  -10    5    9   -1 ]
[   2    3   -4    4   -2    2   -3    4    3   -2 ]
[   2    2   -4    1    2    5    2    5   -1   -1 ]

b (as a column) =
[  5 ]
[  6 ]
[  8 ]
[ -9 ]
[ -9 ]
[ -3 ]
[ -7 ]
[  2 ]
[ -1 ]
[  2 ]

Solve the linear system A x = b (it has a unique solution). Give x_1, …, x_n as one comma-separated list of exact numbers (integers or exact fractions a/b where needed).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `3, -47, -21, 22, 9/2, -8, 13, -3, 6, -10` (`list (rel_tol=0)`)

#### 6. `ladder_v2_rung_3/product_trace` — Trace of a matrix chain product

**Domain:** `product_trace` · **Source:** own generator (answer computed by code) · **Generator:** `r3_chain_trace` (`number of 3×3 matrices K=23`, seed `3501`) · **Selection:** mean 16716 tok, CV 0.198, correct 5/5

```text
Consider the following 23 integer 3×3 matrices.

A1 =
[  0   0  -2 ]
[  0   1   0 ]
[  1   1   0 ]

A2 =
[ -1   2   1 ]
[  0   1   2 ]
[ -1   2  -2 ]

A3 =
[ -1   0   1 ]
[  0   0  -1 ]
[  0   2   1 ]

A4 =
[  2  -1  -2 ]
[ -2   1  -2 ]
[  0   1   0 ]

A5 =
[  2   1   0 ]
[  2   1  -2 ]
[  2  -2   0 ]

A6 =
[ -1   0  -2 ]
[  0   1  -1 ]
[  0   0   2 ]

A7 =
[ -2   0  -1 ]
[  2   0   0 ]
[  1  -1   0 ]

A8 =
[ -1   0   0 ]
[  0   0   1 ]
[  0   1   0 ]

A9 =
[  0  -1   0 ]
[  0   0   1 ]
[  1   1   0 ]

A10 =
[  1   0   0 ]
[ -2   0   2 ]
[  1   1  -1 ]

A11 =
[  1   2   1 ]
[  0   0  -1 ]
[  0  -1   0 ]

A12 =
[  2   0  -1 ]
[  0   1  -1 ]
[ -1   0   1 ]

A13 =
[ -1  -2   1 ]
[  0  -1   0 ]
[ -1  -2   2 ]

A14 =
[  0   0   1 ]
[  1  -1   1 ]
[  0   2   0 ]

A15 =
[ -1  -2   0 ]
[  0   0   1 ]
[  0   2   0 ]

A16 =
[ 1  2  0 ]
[ 0  2  0 ]
[ 1  2  1 ]

A17 =
[  0   0  -1 ]
[ -1   0   1 ]
[  1   1   0 ]

A18 =
[ -1   0   1 ]
[ -1   0   0 ]
[ -2  -1   1 ]

A19 =
[ 0  0  1 ]
[ 0  1  0 ]
[ 1  0  0 ]

A20 =
[ 1  0  1 ]
[ 1  0  0 ]
[ 0  1  1 ]

A21 =
[  0  -1   0 ]
[ -1   0   0 ]
[  0   0  -1 ]

A22 =
[ -1   0   0 ]
[  0   0   1 ]
[  0   1   0 ]

A23 =
[  1   0  -1 ]
[  1  -1   0 ]
[  0   1   0 ]

Compute the trace of the product A1·A2·A3·A4·A5·A6·A7·A8·A9·A10·A11·A12·A13·A14·A15·A16·A17·A18·A19·A20·A21·A22·A23 (multiplied in this order). Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `102` (`num (rel_tol=0)`)

#### 7. `ladder_v2_rung_3/projection` — Orthogonal projection onto a subspace

**Domain:** `projection` · **Source:** own generator (answer computed by code) · **Generator:** `r3_projection` (`number of spanning vectors k (in R^(k+2))=6`, seed `3000`) · **Selection:** mean 16719 tok, CV 0.113, correct 5/5

```text
In R^8 with the standard dot product, let W be the subspace spanned by the 6 linearly independent vectors

w1 = (-1, -1, 1, 1, 0, 1, -1, 1)
w2 = (0, 0, 0, 1, -1, 0, 0, 1)
w3 = (-2, -1, 2, 0, 2, 1, -2, -1)
w4 = (0, 0, 0, 0, 1, 1, -1, 1)
w5 = (-1, 0, 1, 0, 0, 0, -1, -1)
w6 = (3, 1, -2, 1, -1, 0, 2, 3)

and let

b = (1, -5, 4, 3, -2, 1, -2, -1)

Compute the orthogonal projection of b onto W. Give its 8 coordinates as one comma-separated list of exact numbers (integers or exact fractions a/b where needed).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-14/15, -46/15, 71/15, 34/15, -2, 11/5, -1/15, -4/15` (`list (rel_tol=0)`)

#### 8. `ladder_v2_rung_3/qr` — QR decomposition

**Domain:** `qr` · **Source:** own generator (answer computed by code) · **Generator:** `r3_qr` (`matrix size n=6`, seed `3501`) · **Selection:** mean 16728 tok, CV 0.149, correct 5/5

```text
Consider the following 6×6 integer matrix A (it is invertible).

A =
[  0   0   2  -1  -1   1 ]
[  1   0   0   1  -1   0 ]
[  1  -1  -2   2   1   0 ]
[ -1  -1  -2   1   2   0 ]
[ -2   2   2  -5   0  -1 ]
[  0   1   2  -1  -1  -1 ]

Let A = Q·R be its QR decomposition (Gram–Schmidt on the columns of A, left to right), where Q is orthogonal and R is upper-triangular with positive diagonal entries. Give the squares of the diagonal entries of R, R11², …, R66², in this order as one comma-separated list of exact numbers (integers or exact fractions a/b where needed).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `7, 33/7, 56/11, 25/21, 17/50, 1/17` (`list (rel_tol=0)`)

#### 9. `ladder_v2_rung_3/rank` — Matrix rank and pivot columns

**Domain:** `rank` · **Source:** own generator (answer computed by code) · **Generator:** `r3_rank` (`matrix size n=12`, seed `3500`) · **Selection:** mean 16791 tok, CV 0.242, correct 5/5

```text
Consider the following 12×12 integer matrix A.

A =
[  1   3   0   2   0  -2   0   1   6   0   1   0 ]
[ -1  -3   1  -5  -2   4  -1  -2  -7   0   0   0 ]
[  0   0  -1   3   2  -2   2   2   2   0  -2   0 ]
[  0   0  -1   3   2  -2   0   1   3  -1  -1   2 ]
[  1   3   1  -1  -2   0  -1   1   8   0   2   1 ]
[ -1  -3   0  -2   0   2   0  -2  -9   2   2  -3 ]
[  0   0   1  -3  -2   2   0  -1  -3   0  -1  -1 ]
[  0   0   1  -3  -2   2  -1  -2  -4   2   4  -3 ]
[ -1  -3   1  -5  -2   4   0   0  -3  -2  -4   3 ]
[ -1  -3   1  -5  -2   4  -2  -2  -5  -1  -1   2 ]
[  1   3  -1   5   2  -4   2   3   8  -1  -2   1 ]
[ -1  -3   0  -2   0   2   1  -1  -8   2   1  -3 ]

Find the rank r of A and its pivot columns: the columns that are not linear combinations of the columns to their left (equivalently, the columns containing the leading 1s of the reduced row echelon form of A). Give r followed by the 1-based indices of the pivot columns in increasing order, as one comma-separated list of integers (r, c_1, …, c_r).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `6, 1, 3, 7, 8, 10, 11` (`list (rel_tol=0)`)

#### 10. `ladder_v2_rung_3/rref` — Reduced row echelon form

**Domain:** `rref` · **Source:** own generator (answer computed by code) · **Generator:** `r3_rref` (`number of rows m (columns m+2)=8`, seed `3000`) · **Selection:** mean 18233 tok, CV 0.095, correct 5/5

```text
Consider the following 8×10 integer matrix A.

A =
[   1    1    1    1    1    2    0   -1    1   -3 ]
[  -1    0    0    0   -1    0    1    2    0    8 ]
[   0    1    2    0   -4    4    2    0    0    4 ]
[   1    2    3    0   -6    6    1    0    1    1 ]
[   1    0    1    0    0    2    2   -5    0   -9 ]
[   1    2    3    0   -6    6    0    2   -1    4 ]
[   1    0   -1    0    2   -2   -3   -1    1  -10 ]
[  -1   -2   -3    0    6   -6   -2    1   -2   -1 ]

Compute the reduced row echelon form R of A (leading entries equal to 1, zeros above and below every leading 1, zero rows at the bottom). Give all 80 entries of R row by row (first row left to right, then the second row, and so on, including zero rows) as one comma-separated list of exact numbers (integers or exact fractions a/b where needed).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, -2, 0, 0, 0, 0, 0, 0, 0, 1, 0, -1, 2, 0, 0, 0, -1, 0, 0, 0, 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0` (`list (rel_tol=0)`)

</details>

### Rung 4 — Single template: 6x6 determinants (`bench/ladder/set_v2/rung_4.jsonl`)

| # | ID | Domain | Title | Source | Check | Reference Answer |
|---:|---|---|---|---|---|---|
| 1 | `ladder_v2_rung_4/determinant_01` | `determinant_01` | Determinant of an integer matrix *(Prelude for Paper Set 3 (Single template))* | own generator (answer computed by code) | `num (rel_tol=0)` | `8102` |
| 2 | `ladder_v2_rung_4/determinant_02` | `determinant_02` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-292` |
| 3 | `ladder_v2_rung_4/determinant_03` | `determinant_03` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `2804` |
| 4 | `ladder_v2_rung_4/determinant_04` | `determinant_04` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `1248` |
| 5 | `ladder_v2_rung_4/determinant_05` | `determinant_05` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-7050` |
| 6 | `ladder_v2_rung_4/determinant_06` | `determinant_06` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `4635` |
| 7 | `ladder_v2_rung_4/determinant_07` | `determinant_07` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-816` |
| 8 | `ladder_v2_rung_4/determinant_08` | `determinant_08` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `636` |
| 9 | `ladder_v2_rung_4/determinant_09` | `determinant_09` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-3584` |
| 10 | `ladder_v2_rung_4/determinant_10` | `determinant_10` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-1300` |

<details>
<summary>Full problem statements (10 tasks)</summary>

#### 1. `ladder_v2_rung_4/determinant_01` — Determinant of an integer matrix

**Domain:** `determinant_01` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4000`) · **Selection:** mean 17843 tok, CV 0.117, correct 5/5

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[  2  -1  -1   2   2   2 ]
[ -3  -4   3   4   2   0 ]
[  0  -1   2   0  -3   1 ]
[  0   0   2  -3  -1  -1 ]
[ -1   4   4   3   2   0 ]
[ -4  -2   0   1   1   4 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `8102` (`num (rel_tol=0)`)

#### 2. `ladder_v2_rung_4/determinant_02` — Determinant of an integer matrix

**Domain:** `determinant_02` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4002`) · **Selection:** mean 17653 tok, CV 0.136, correct 5/5

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[  4  -1   1   2  -2  -2 ]
[ -2  -2   2   0   1   4 ]
[  0   1   2  -1  -1  -3 ]
[ -4  -2   1  -4   3   3 ]
[  0   0  -1   4   4  -3 ]
[ -4  -1   1  -2   4   0 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-292` (`num (rel_tol=0)`)

#### 3. `ladder_v2_rung_4/determinant_03` — Determinant of an integer matrix

**Domain:** `determinant_03` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4004`) · **Selection:** mean 16140 tok, CV 0.134, correct 5/5

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[  0   2   3  -4  -2   3 ]
[  2   0   2   2   4  -4 ]
[  0  -4  -2   3  -2  -1 ]
[  4   4  -3   1   0   3 ]
[  2  -2   4  -3   0   1 ]
[  1   3   1  -4   4   4 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `2804` (`num (rel_tol=0)`)

#### 4. `ladder_v2_rung_4/determinant_04` — Determinant of an integer matrix

**Domain:** `determinant_04` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4006`) · **Selection:** mean 16166 tok, CV 0.215, correct 7/8

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[  1   0  -2  -4  -2   1 ]
[  4  -3   1   4   2  -3 ]
[  1  -4   0  -1  -2  -1 ]
[  2   4  -2   1   2   4 ]
[  3  -2  -3  -2  -2  -4 ]
[  2   0   3  -1   4   3 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `1248` (`num (rel_tol=0)`)

#### 5. `ladder_v2_rung_4/determinant_05` — Determinant of an integer matrix

**Domain:** `determinant_05` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4009`) · **Selection:** mean 17626 tok, CV 0.235, correct 8/8

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[  1   0  -4   1   4   3 ]
[  3   0   2   4  -3  -2 ]
[  2   2   0   4   2  -3 ]
[  2   3  -3  -1  -4   4 ]
[ -4  -4  -3   4  -1  -3 ]
[  2  -2   2   4  -2   0 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-7050` (`num (rel_tol=0)`)

#### 6. `ladder_v2_rung_4/determinant_06` — Determinant of an integer matrix

**Domain:** `determinant_06` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4012`) · **Selection:** mean 15586 tok, CV 0.13, correct 5/5

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[  2  -3   0   0   0   0 ]
[  1   3   3  -1   0   3 ]
[ -1  -4   4   2  -4  -2 ]
[  1  -3   2  -1   2   0 ]
[ -4  -3  -4  -1   0   1 ]
[  2  -3  -1   0   3   4 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `4635` (`num (rel_tol=0)`)

#### 7. `ladder_v2_rung_4/determinant_07` — Determinant of an integer matrix

**Domain:** `determinant_07` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4018`) · **Selection:** mean 18222 tok, CV 0.09, correct 5/5

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[  4   0   3  -2  -4  -4 ]
[  0  -1  -2   2   3   4 ]
[  1  -4   4  -4  -2  -1 ]
[  3   1   2   1  -2   1 ]
[  3  -4  -1   1  -1  -1 ]
[ -3   0   2   2  -2   1 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-816` (`num (rel_tol=0)`)

#### 8. `ladder_v2_rung_4/determinant_08` — Determinant of an integer matrix

**Domain:** `determinant_08` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4023`) · **Selection:** mean 17111 tok, CV 0.161, correct 5/5

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[ -3   4  -1  -3  -4   2 ]
[ -1  -1   3   0   2   1 ]
[  4   3   3   0  -1  -1 ]
[  1   4   1   3  -1   2 ]
[  1   4   2   3   4   2 ]
[ -1   1   3   3   4   3 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `636` (`num (rel_tol=0)`)

#### 9. `ladder_v2_rung_4/determinant_09` — Determinant of an integer matrix

**Domain:** `determinant_09` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4505`) · **Selection:** mean 16663 tok, CV 0.243, correct 5/5

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[ -2  -1  -1   3  -3  -1 ]
[  1  -1   4   4   0  -3 ]
[  4  -3  -1  -4   0   2 ]
[ -2   1   1  -4  -1  -1 ]
[  4   4   1  -2   0   4 ]
[  0  -3   0   0  -2   0 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-3584` (`num (rel_tol=0)`)

#### 10. `ladder_v2_rung_4/determinant_10` — Determinant of an integer matrix

**Domain:** `determinant_10` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4506`) · **Selection:** mean 15414 tok, CV 0.23, correct 5/5

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[  4   0  -4   1   3  -3 ]
[  0   3   1  -4  -2   3 ]
[ -3   1  -4   1   1   1 ]
[  0   2  -3  -2   2   0 ]
[ -4   2  -4  -3   0  -2 ]
[  0  -1   2  -2   4   1 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-1300` (`num (rel_tol=0)`)

</details>

## 3. Ladder `v1` (Initial Semantic-Similarity Ladder)

First-generation 4-rung ladder (~17–18k median tokens on `DeepSeek-V4-Flash`), used in stateful pilot and replicate studies.

### Rung 1 — Distinct fields (`bench/ladder/rung_1.jsonl`)

| # | ID | Domain | Title | Source | Check | Reference Answer |
|---:|---|---|---|---|---|---|
| 1 | `ladder_rung_1/linear_algebra` | `linear_algebra` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `2019` |
| 2 | `ladder_rung_1/calendar` | `calendar` | Day of the week for Gregorian dates | own generator (answer computed by code) | `list` | `Saturday,Saturday,Thursday,Friday,Tuesday,Wednesday,Wedne...` |
| 3 | `ladder_rung_1/chemistry` | `chemistry` | Salt mixture composition from mass loss | own generator (answer computed by code) | `list (rel_tol=0.003)` | `20.1,74.1,29.9,83.0,41.0` |
| 4 | `ladder_rung_1/cryptography` | `cryptography` | Vigenere cipher decryption with key | own generator (answer computed by code) | `exact` | `WHATROOFKNOWTHATMEETINTOWHATRESTWESTFOLLOWBRINGVOICEFALLC...` |
| 5 | `ladder_rung_1/computer_science` | `computer_science` | Stack machine program execution | own generator (answer computed by code) | `num (rel_tol=0)` | `2709` |
| 6 | `ladder_rung_1/economics` | `economics` | Cournot equilibrium with inactive firms | own generator (answer computed by code) | `num (rel_tol=0)` | `16037/123` |
| 7 | `ladder_rung_1/finance` | `finance` | Loan balance with prepayments | own generator (answer computed by code) | `num (rel_tol=0)` | `26960.19` |
| 8 | `ladder_rung_1/genetics` | `genetics` | Selection in a one-locus model | own generator (answer computed by code) | `num (rel_tol=0.001)` | `0.6379` |
| 9 | `ladder_rung_1/linguistics` | `linguistics` | Sorting words by an invented alphabet | own generator (answer computed by code) | `list` | `bozore,bopo,boriru,bipi,bir,bubob,bunou,buzizuo,nuribeb,n...` |
| 10 | `ladder_rung_1/algorithms` | `algorithms` | Shortest paths in a weighted directed graph | own generator in the style of CLRS-Text (dijkstra / floyd_warshall tasks) | `list (rel_tol=0)` | `0,21,13,12,25,31,15,28,17,18,22,13,1,11,25,14,25,28,25,7,...` |

<details>
<summary>Full problem statements (10 tasks)</summary>

#### 1. `ladder_rung_1/linear_algebra` — Determinant of an integer matrix

**Domain:** `linear_algebra` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `1000`)

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[ -1   0   0   0  -2  -2 ]
[ -4   4  -2   0  -1   2 ]
[  4   2   0  -1   1   3 ]
[ -3   0   3   1  -1   3 ]
[ -2  -1  -2   0   0   2 ]
[  2  -4   2  -3  -4   0 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `2019` (`num (rel_tol=0)`)

#### 2. `ladder_rung_1/calendar` — Day of the week for Gregorian dates

**Domain:** `calendar` · **Source:** own generator (answer computed by code) · **Generator:** `r1_cal_weekday` (`number of dates=64`, seed `1000`)

```text
For each of the following dates in the Gregorian calendar (extended to all years shown; leap years are years divisible by 4, except years divisible by 100 that are not divisible by 400), find the day of the week.

1. 16 September 2400
2. 30 September 2400
3. 1 July 1954
4. 16 September 2253
5. 13 October 2246
6. 22 January 2098
7. 18 July 2187
8. 7 March 1882
9. 2 June 1812
10. 9 July 1812
11. 26 February 1798
12. 20 October 2193
13. 20 March 1961
14. 13 June 2240
15. 5 April 2206
16. 27 February 1913
17. 10 February 2243
18. 14 December 1676
19. 18 July 2095
20. 12 August 2231
21. 12 May 1811
22. 27 July 2193
23. 13 June 1948
24. 7 November 2051
25. 8 November 1928
26. 17 December 2089
27. 5 December 2280
28. 19 October 2264
29. 14 September 1820
30. 22 November 2210
31. 2 August 2006
32. 25 November 2125
33. 15 January 1920
34. 13 June 1671
35. 15 December 2084
36. 22 October 2225
37. 16 November 2049
38. 31 January 1954
39. 28 August 1859
40. 16 March 2249
41. 8 August 2071
42. 2 January 2057
43. 29 September 1616
44. 2 January 2312
45. 23 November 2069
46. 12 July 2106
47. 8 July 2138
48. 10 February 1886
49. 7 July 1908
50. 26 April 2265
51. 26 January 1634
52. 17 April 1973
53. 1 August 2393
54. 30 March 1732
55. 10 April 1828
56. 8 April 2379
57. 17 May 1865
58. 9 January 2160
59. 4 January 2225
60. 3 August 2296
61. 23 December 2054
62. 29 March 1726
63. 12 April 2262
64. 27 October 1616

Give the 64 weekday names in English (Monday, Tuesday, …), separated by commas, in the order of the dates.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `Saturday,Saturday,Thursday,Friday,Tuesday,Wednesday,Wednesday,Tuesday,Tuesday,Thursday,Monday,Sunday,Monday,Saturday,Saturday,Thursday,Friday,Monday,Monday,Friday,Sunday,Saturday,Sunday,Tuesday,Thursday,Saturday,Sunday,Wednesday,Thursday,Thursday,Wednesday,Sunday,Thursday,Saturday,Friday,Saturday,Tuesday,Sunday,Sunday,Friday,Saturday,Tuesday,Thursday,Tuesday,Saturday,Monday,Tuesday,Wednesday,Tuesday,Wednesday,Thursday,Tuesday,Sunday,Sunday,Thursday,Sunday,Wednesday,Wednesday,Tuesday,Monday,Wednesday,Friday,Saturday,Thursday` (`list`)

#### 3. `ladder_rung_1/chemistry` — Salt mixture composition from mass loss

**Domain:** `chemistry` · **Source:** own generator (answer computed by code) · **Generator:** `r1_chem_mixture` (`number of samples=5`, seed `1000`)

```text
Each sample below is a mixture of exactly two compounds. Every sample is heated strongly until its mass no longer changes. On heating the compounds behave as follows (water vapour and carbon dioxide escape completely; the solid products shown are stable and remain in the residue; nothing else happens):
  NaHCO3: 2 NaHCO3 → Na2CO3 + H2O + CO2
  MgCO3: MgCO3 → MgO + CO2
  CaCO3: CaCO3 → CaO + CO2
  ZnCO3: ZnCO3 → ZnO + CO2
  CuSO4·5H2O: CuSO4·5H2O → CuSO4 + 5 H2O
  Na2CO3·10H2O: Na2CO3·10H2O → Na2CO3 + 10 H2O
  NaCl: NaCl does not change
  K2CO3: K2CO3 does not change

Atomic masses: H = 1.008, C = 12.011, O = 15.999, Na = 22.990, Mg = 24.305, S = 32.06, Cl = 35.45, K = 39.098, Ca = 40.078, Cu = 63.546, Zn = 65.38.

Samples (initial mass of the mixture; mass of the solid residue after heating):
1. 19.02 g of a mixture of ZnCO3 and Na2CO3·10H2O; mass of the residue 8.11 g.
2. 13.09 g of a mixture of Na2CO3·10H2O and CuSO4·5H2O; mass of the residue 5.76 g.
3. 5.84 g of a mixture of K2CO3 and CaCO3; mass of the residue 4.04 g.
4. 26.48 g of a mixture of K2CO3 and MgCO3; mass of the residue 24.13 g.
5. 22.60 g of a mixture of NaHCO3 and NaCl; mass of the residue 19.18 g.

For each sample, find the mass percentage of the FIRST-named compound in the original mixture. Use the atomic masses above and keep at least 5 significant figures in intermediate results. Give the 5 percentages rounded to 1 decimal place, separated by commas, in the order of the samples.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `20.1,74.1,29.9,83.0,41.0` (`list (rel_tol=0.003)`)

#### 4. `ladder_rung_1/cryptography` — Vigenere cipher decryption with key

**Domain:** `cryptography` · **Source:** own generator (answer computed by code) · **Generator:** `r1_crypto_vigenere` (`ciphertext length, letters=80`, seed `1000`)

```text
A message (English words written together, letters only, no spaces) was encrypted with the Vigenère cipher. Letters are numbered A = 0, B = 1, …, Z = 25; the key is repeated over the whole message, and the i-th ciphertext letter is C_i = (P_i + K_i) mod 26, where K_i is the key letter at position i (so decryption is P_i = (C_i − K_i) mod 26).

Key: CAOOPU

Ciphertext (80 letters, written in groups of five only for readability; the key continues across group boundaries):
YHOHG IQFYB DQVHO HBYGT WBIIY HOHGY UTKSH NHOZZ DQDRW BVPQI QSUUN LQFDM UOTHT HULSS EYPTS FLITK

Decrypt the message. Give the plaintext as one string of uppercase letters without spaces.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `WHATROOFKNOWTHATMEETINTOWHATRESTWESTFOLLOWBRINGVOICEFALLCROSSOFTENSLEEPENTERWORK` (`exact`)

#### 5. `ladder_rung_1/computer_science` — Stack machine program execution

**Domain:** `computer_science` · **Source:** own generator (answer computed by code) · **Generator:** `r1_cs_stack` (`number of instructions=450`, seed `1000`)

```text
A stack machine holds a stack of integers, initially empty. It executes the instructions below once, in order (there are no jumps). Instruction semantics:
  PUSH k — push the integer k;
  ADD — pop x (the top), pop y, push y + x;
  SUB — pop x (the top), pop y, push y − x;
  MUL — pop x (the top), pop y, push y × x;
  DUP — push a copy of the top element;
  OVER — push a copy of the element just below the top;
  SWAP — exchange the two top elements;
  POP — remove the top element.
Every instruction is valid at the point where it is executed (the stack never underflows).

Program (450 instructions):
  1. PUSH 19
  2. PUSH 16
  3. MUL
  4. PUSH 10
  5. PUSH 1
  6. PUSH 17
  7. PUSH 12
  8. PUSH 5
  9. ADD
 10. POP
 11. PUSH 14
 12. SWAP
 13. OVER
 14. SUB
 15. PUSH 13
 16. MUL
 17. PUSH 9
 18. ADD
 19. SUB
 20. POP
 21. SUB
 22. ADD
 23. PUSH 14
 24. ADD
 25. PUSH 3
 26. PUSH 20
 27. SUB
 28. PUSH 8
 29. PUSH 9
 30. SWAP
 31. SUB
 32. POP
 33. SWAP
 34. POP
 35. DUP
 36. ADD
 37. DUP
 38. SUB
 39. PUSH 15
 40. SWAP
 41. SUB
 42. PUSH 8
 43. PUSH 3
 44. MUL
 45. POP
 46. PUSH 13
 47. ADD
 48. PUSH 14
 49. ADD
 50. PUSH 1
 51. ADD
 52. DUP
 53. SUB
 54. PUSH 17
 55. OVER
 56. SUB
 57. SWAP
 58. ADD
 59. PUSH 7
 60. SUB
 61. DUP
 62. SUB
 63. PUSH 19
 64. ADD
 65. PUSH 13
 66. PUSH 13
 67. POP
 68. OVER
 69. SUB
 70. PUSH 15
 71. OVER
 72. ADD
 73. ADD
 74. OVER
 75. SUB
 76. MUL
 77. PUSH 5
 78. PUSH 15
 79. OVER
 80. ADD
 81. PUSH 6
 82. SWAP
 83. SUB
 84. PUSH 11
 85. DUP
 86. SWAP
 87. PUSH 5
 88. SUB
 89. SUB
 90. SUB
 91. SWAP
 92. OVER
 93. SUB
 94. PUSH 20
 95. SWAP
 96. OVER
 97. PUSH 6
 98. OVER
 99. SWAP
100. OVER
101. ADD
102. OVER
103. ADD
104. ADD
105. POP
106. DUP
107. SUB
108. PUSH 3
109. SUB
110. MUL
111. SUB
112. ADD
113. ADD
114. PUSH 18
115. ADD
116. PUSH 5
117. ADD
118. DUP
119. SWAP
120. POP
121. PUSH 5
122. SUB
123. PUSH 2
124. ADD
125. DUP
126. ADD
127. PUSH 3
128. OVER
129. SUB
130. PUSH 13
131. PUSH 6
132. ADD
133. ADD
134. PUSH 14
135. PUSH 1
136. DUP
137. MUL
138. ADD
139. ADD
140. OVER
141. PUSH 4
142. SUB
143. SUB
144. PUSH 3
145. ADD
146. ADD
147. PUSH 3
148. POP
149. PUSH 12
150. SUB
151. PUSH 4
152. ADD
153. PUSH 13
154. SUB
155. PUSH 20
156. SUB
157. PUSH 7
158. SWAP
159. SUB
160. PUSH 13
161. DUP
162. MUL
163. POP
164. PUSH 10
165. PUSH 4
166. SUB
167. PUSH 9
168. DUP
169. ADD
170. SWAP
171. SWAP
172. MUL
173. PUSH 15
174. PUSH 15
175. DUP
176. DUP
177. SUB
178. SUB
179. MUL
180. POP
181. DUP
182. SWAP
183. SWAP
184. POP
185. PUSH 6
186. SUB
187. PUSH 11
188. OVER
189. POP
190. SUB
191. ADD
192. PUSH 5
193. POP
194. PUSH 5
195. MUL
196. PUSH 3
197. OVER
198. OVER
199. PUSH 20
200. ADD
201. PUSH 5
202. SUB
203. OVER
204. ADD
205. PUSH 1
206. SUB
207. ADD
208. SUB
209. PUSH 17
210. ADD
211. SWAP
212. ADD
213. PUSH 8
214. ADD
215. PUSH 4
216. DUP
217. ADD
218. SUB
219. DUP
220. PUSH 6
221. PUSH 15
222. ADD
223. PUSH 15
224. ADD
225. OVER
226. PUSH 11
227. SUB
228. OVER
229. PUSH 15
230. ADD
231. SWAP
232. POP
233. DUP
234. DUP
235. SUB
236. PUSH 4
237. ADD
238. MUL
239. SWAP
240. SUB
241. PUSH 13
242. PUSH 9
243. SUB
244. ADD
245. ADD
246. DUP
247. OVER
248. PUSH 9
249. ADD
250. DUP
251. POP
252. POP
253. PUSH 12
254. ADD
255. DUP
256. ADD
257. PUSH 17
258. ADD
259. PUSH 6
260. PUSH 11
261. SUB
262. OVER
263. ADD
264. SUB
265. PUSH 5
266. MUL
267. OVER
268. OVER
269. PUSH 8
270. SUB
271. SUB
272. ADD
273. POP
274. SUB
275. DUP
276. ADD
277. DUP
278. ADD
279. PUSH 4
280. ADD
281. PUSH 13
282. SUB
283. PUSH 5
284. PUSH 3
285. SUB
286. PUSH 4
287. DUP
288. PUSH 4
289. SUB
290. PUSH 13
291. OVER
292. ADD
293. ADD
294. SUB
295. PUSH 1
296. PUSH 8
297. OVER
298. OVER
299. OVER
300. ADD
301. SWAP
302. OVER
303. ADD
304. SWAP
305. SUB
306. MUL
307. MUL
308. POP
309. POP
310. PUSH 6
311. MUL
312. OVER
313. DUP
314. SWAP
315. ADD
316. SUB
317. PUSH 11
318. PUSH 16
319. SUB
320. SUB
321. PUSH 2
322. SWAP
323. MUL
324. SUB
325. PUSH 3
326. PUSH 20
327. OVER
328. POP
329. PUSH 20
330. SUB
331. PUSH 4
332. PUSH 20
333. POP
334. SUB
335. SUB
336. OVER
337. ADD
338. OVER
339. SUB
340. PUSH 1
341. PUSH 18
342. PUSH 18
343. DUP
344. ADD
345. SUB
346. SUB
347. ADD
348. PUSH 18
349. PUSH 12
350. OVER
351. ADD
352. SUB
353. POP
354. SUB
355. PUSH 10
356. PUSH 5
357. OVER
358. SUB
359. POP
360. ADD
361. DUP
362. OVER
363. ADD
364. ADD
365. DUP
366. POP
367. PUSH 13
368. PUSH 2
369. OVER
370. POP
371. ADD
372. ADD
373. PUSH 15
374. SWAP
375. ADD
376. DUP
377. SUB
378. DUP
379. PUSH 20
380. PUSH 18
381. POP
382. ADD
383. ADD
384. PUSH 10
385. PUSH 14
386. MUL
387. PUSH 18
388. PUSH 11
389. MUL
390. DUP
391. PUSH 8
392. PUSH 3
393. OVER
394. SUB
395. POP
396. SUB
397. OVER
398. ADD
399. SUB
400. ADD
401. OVER
402. ADD
403. PUSH 16
404. POP
405. PUSH 17
406. DUP
407. MUL
408. SWAP
409. OVER
410. ADD
411. DUP
412. ADD
413. SUB
414. PUSH 12
415. OVER
416. SWAP
417. MUL
418. SWAP
419. DUP
420. ADD
421. PUSH 9
422. ADD
423. POP
424. SUB
425. PUSH 13
426. PUSH 18
427. SUB
428. PUSH 7
429. SUB
430. PUSH 9
431. SUB
432. ADD
433. PUSH 7
434. PUSH 3
435. OVER
436. POP
437. SUB
438. PUSH 16
439. OVER
440. PUSH 18
441. MUL
442. PUSH 18
443. SUB
444. PUSH 15
445. ADD
446. SUB
447. ADD
448. ADD
449. PUSH 11
450. ADD

What integer is on top of the stack after the last instruction? Give it as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `2709` (`num (rel_tol=0)`)

#### 6. `ladder_rung_1/economics` — Cournot equilibrium with inactive firms

**Domain:** `economics` · **Source:** own generator (answer computed by code) · **Generator:** `r1_econ_cournot` (`number of firms=176`, seed `1000`)

```text
176 firms compete in quantities (Cournot) in a market with inverse demand P = 7861 − 5·Q, where Q is the total quantity. Each firm i has a constant marginal cost c_i and no fixed cost, and chooses its quantity q_i ≥ 0 simultaneously to maximise its own profit (P − c_i)·q_i. Marginal costs:
  Firm 1: c = 66
  Firm 2: c = 77
  Firm 3: c = 156
  Firm 4: c = 91
  Firm 5: c = 59
  Firm 6: c = 144
  Firm 7: c = 169
  Firm 8: c = 153
  Firm 9: c = 27
  Firm 10: c = 138
  Firm 11: c = 25
  Firm 12: c = 54
  Firm 13: c = 46
  Firm 14: c = 94
  Firm 15: c = 40
  Firm 16: c = 143
  Firm 17: c = 152
  Firm 18: c = 111
  Firm 19: c = 167
  Firm 20: c = 119
  Firm 21: c = 84
  Firm 22: c = 156
  Firm 23: c = 20
  Firm 24: c = 38
  Firm 25: c = 85
  Firm 26: c = 85
  Firm 27: c = 71
  Firm 28: c = 93
  Firm 29: c = 156
  Firm 30: c = 75
  Firm 31: c = 144
  Firm 32: c = 84
  Firm 33: c = 104
  Firm 34: c = 170
  Firm 35: c = 34
  Firm 36: c = 55
  Firm 37: c = 20
  Firm 38: c = 66
  Firm 39: c = 58
  Firm 40: c = 89
  Firm 41: c = 63
  Firm 42: c = 64
  Firm 43: c = 25
  Firm 44: c = 84
  Firm 45: c = 51
  Firm 46: c = 32
  Firm 47: c = 72
  Firm 48: c = 158
  Firm 49: c = 32
  Firm 50: c = 142
  Firm 51: c = 152
  Firm 52: c = 155
  Firm 53: c = 152
  Firm 54: c = 151
  Firm 55: c = 71
  Firm 56: c = 72
  Firm 57: c = 57
  Firm 58: c = 81
  Firm 59: c = 167
  Firm 60: c = 144
  Firm 61: c = 51
  Firm 62: c = 84
  Firm 63: c = 54
  Firm 64: c = 102
  Firm 65: c = 63
  Firm 66: c = 143
  Firm 67: c = 154
  Firm 68: c = 134
  Firm 69: c = 62
  Firm 70: c = 143
  Firm 71: c = 154
  Firm 72: c = 56
  Firm 73: c = 65
  Firm 74: c = 100
  Firm 75: c = 90
  Firm 76: c = 76
  Firm 77: c = 60
  Firm 78: c = 58
  Firm 79: c = 160
  Firm 80: c = 155
  Firm 81: c = 159
  Firm 82: c = 59
  Firm 83: c = 79
  Firm 84: c = 116
  Firm 85: c = 73
  Firm 86: c = 55
  Firm 87: c = 26
  Firm 88: c = 135
  Firm 89: c = 149
  Firm 90: c = 38
  Firm 91: c = 120
  Firm 92: c = 172
  Firm 93: c = 58
  Firm 94: c = 134
  Firm 95: c = 47
  Firm 96: c = 114
  Firm 97: c = 95
  Firm 98: c = 155
  Firm 99: c = 86
  Firm 100: c = 38
  Firm 101: c = 167
  Firm 102: c = 136
  Firm 103: c = 36
  Firm 104: c = 58
  Firm 105: c = 23
  Firm 106: c = 172
  Firm 107: c = 151
  Firm 108: c = 46
  Firm 109: c = 63
  Firm 110: c = 153
  Firm 111: c = 133
  Firm 112: c = 86
  Firm 113: c = 90
  Firm 114: c = 62
  Firm 115: c = 162
  Firm 116: c = 104
  Firm 117: c = 152
  Firm 118: c = 92
  Firm 119: c = 51
  Firm 120: c = 62
  Firm 121: c = 120
  Firm 122: c = 34
  Firm 123: c = 116
  Firm 124: c = 66
  Firm 125: c = 32
  Firm 126: c = 117
  Firm 127: c = 110
  Firm 128: c = 40
  Firm 129: c = 62
  Firm 130: c = 134
  Firm 131: c = 138
  Firm 132: c = 61
  Firm 133: c = 166
  Firm 134: c = 29
  Firm 135: c = 78
  Firm 136: c = 101
  Firm 137: c = 143
  Firm 138: c = 46
  Firm 139: c = 146
  Firm 140: c = 70
  Firm 141: c = 157
  Firm 142: c = 135
  Firm 143: c = 76
  Firm 144: c = 120
  Firm 145: c = 162
  Firm 146: c = 41
  Firm 147: c = 50
  Firm 148: c = 80
  Firm 149: c = 167
  Firm 150: c = 108
  Firm 151: c = 87
  Firm 152: c = 93
  Firm 153: c = 33
  Firm 154: c = 42
  Firm 155: c = 51
  Firm 156: c = 54
  Firm 157: c = 23
  Firm 158: c = 79
  Firm 159: c = 83
  Firm 160: c = 160
  Firm 161: c = 67
  Firm 162: c = 93
  Firm 163: c = 108
  Firm 164: c = 134
  Firm 165: c = 32
  Firm 166: c = 20
  Firm 167: c = 159
  Firm 168: c = 33
  Firm 169: c = 63
  Firm 170: c = 43
  Firm 171: c = 42
  Firm 172: c = 146
  Firm 173: c = 101
  Firm 174: c = 71
  Firm 175: c = 32
  Firm 176: c = 97

In the Nash equilibrium some high-cost firms may find it optimal to produce zero. Find the equilibrium market price P. Give it exactly, as a reduced fraction p/q (or an integer).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `16037/123` (`num (rel_tol=0)`)

#### 7. `ladder_rung_1/finance` — Loan balance with prepayments

**Domain:** `finance` · **Source:** own generator (answer computed by code) · **Generator:** `r1_fin_loan` (`number of months=84`, seed `1000`)

```text
A loan has an outstanding balance of $53947.92 at the start of month 1. The nominal annual interest rate is 7.80%, i.e. the monthly interest rate is 0.65%. Every month the following happens, in this order:
  1. interest = (balance at the start of the month) × (monthly rate in effect for that month), rounded to the nearest cent (half a cent rounds up);
  2. the interest is added to the balance and the regular payment of $445.00 is subtracted;
  3. if an extra prepayment is scheduled for that month, it is subtracted as well.
The balance after step 3 is the balance at the start of the next month. The regular payment stays $445.00 for the whole period. Scheduled events:
- At the end of month 3, after the regular payment, an extra prepayment of $1280.00 is made.
- At the end of month 8, after the regular payment, an extra prepayment of $2394.09 is made.
- At the end of month 10, after the regular payment, an extra prepayment of $215.00 is made.
- Starting with month 26, the monthly interest rate becomes 0.55% (annual 6.60%).
- Starting with month 27, the monthly interest rate becomes 0.50% (annual 6.00%).
- Starting with month 32, the monthly interest rate becomes 0.45% (annual 5.40%).
- Starting with month 36, the monthly interest rate becomes 0.40% (annual 4.80%).
- At the end of month 39, after the regular payment, an extra prepayment of $2137.00 is made.
- Starting with month 41, the monthly interest rate becomes 0.50% (annual 6.00%).
- At the end of month 57, after the regular payment, an extra prepayment of $1858.98 is made.
- At the end of month 70, after the regular payment, an extra prepayment of $722.00 is made.
- Starting with month 79, the monthly interest rate becomes 0.60% (annual 7.20%).
- Starting with month 81, the monthly interest rate becomes 0.75% (annual 9.00%).
- Starting with month 82, the monthly interest rate becomes 0.65% (annual 7.80%).

What is the outstanding balance at the end of month 84 (after all steps of month 84)? Give the amount in dollars with exactly two decimals, without the $ sign and without thousands separators (e.g. 12345.67).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `26960.19` (`num (rel_tol=0)`)

#### 8. `ladder_rung_1/genetics` — Selection in a one-locus model

**Domain:** `genetics` · **Source:** own generator (answer computed by code) · **Generator:** `r1_gen_selection` (`number of generations=10`, seed `1000`)

```text
A diploid population has one locus with two alleles, A and a. Genotype fitnesses (relative viabilities) are w(AA) = 0.70, w(Aa) = 0.80, w(aa) = 0.95. Generations are discrete and non-overlapping, mating is random (Hardy–Weinberg proportions among zygotes), there is no mutation, migration or drift. If p is the frequency of A in one generation, the frequency in the next generation is

  p' = (p²·w(AA) + p·q·w(Aa)) / (p²·w(AA) + 2·p·q·w(Aa) + q²·w(aa)),  where q = 1 − p.

The initial frequency is p₀ = 0.88. Rounding rule: after computing each generation, round p' to 4 decimal places (round half up) and use this rounded value for the next generation.

What is the frequency of A after 10 generations (p_10)? Give it rounded to 4 decimal places.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `0.6379` (`num (rel_tol=0.001)`)

#### 9. `ladder_rung_1/linguistics` — Sorting words by an invented alphabet

**Domain:** `linguistics` · **Source:** own generator (answer computed by code) · **Generator:** `r1_ling_alphabet` (`number of words=79`, seed `1000`)

```text
An invented language uses only the following 12 letters, and its alphabetical order is (from first to last):

  b < n < z < o < i < p < t < u < e < r < k < d

Words are compared letter by letter from the left: at the first position where they differ, the word whose letter comes earlier in this alphabet comes first. (No word in the list is a beginning of another.)

Sort the following 79 words in increasing alphabetical order of this language:

kbozpuz, bozore, kndub, doneti, tzodu, kbi, tiu, kboez, kir, kndp, bubob, ziper, potib, ponib, kbozour, koi, boriru, zitin, tzopk, kboepzrr, nuritzi, ponetd, zizzui, kurii, kize, kbkor, rzrn, ponkbk, nuribeb, zipd, kboeood, porik, tzke, rubobuk, tedoi, potinp, poneb, dozu, kndudu, kbok, ribuz, teno, konikb, zitio, zin, rido, bunou, ponorbn, buzizuo, ponozi, kiden, kut, poneu, koe, zipnn, kotri, tio, kiori, rinbt, kod, kuniti, ponuzz, tekzud, bir, kokn, kuuzk, kop, tzkn, zipipt, rit, kbrer, zir, tenpdpe, kond, bopo, ribbbei, nee, potiz, bipi

Give the sorted words separated by commas, first word first.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `bozore,bopo,boriru,bipi,bir,bubob,bunou,buzizuo,nuribeb,nuritzi,nee,zin,zizzui,zipnn,zipipt,ziper,zipd,zitin,zitio,zir,ponozi,ponorbn,ponib,ponuzz,poneb,ponetd,poneu,ponkbk,potib,potinp,potiz,porik,tzopk,tzodu,tzkn,tzke,tio,tiu,teno,tenpdpe,tekzud,tedoi,rzrn,ribbbei,ribuz,rinbt,rit,rido,rubobuk,kbozour,kbozpuz,kboez,kboeood,kboepzrr,kbok,kbi,kbrer,kbkor,kndp,kndub,kndudu,konikb,kond,koi,kop,kotri,koe,kokn,kod,kize,kiori,kir,kiden,kuniti,kut,kuuzk,kurii,doneti,dozu` (`list`)

#### 10. `ladder_rung_1/algorithms` — Shortest paths in a weighted directed graph

**Domain:** `algorithms` · **Source:** own generator in the style of CLRS-Text (dijkstra / floyd_warshall tasks) · **Generator:** `r1d_shortest_paths` (`number of vertices N=44`, seed `1000`)

```text
A weighted directed graph has 44 vertices numbered 0 to 43 and the following 110 directed edges, written `u -> v : w` (an edge from u to v of weight w):

41 -> 3 : 7
30 -> 2 : 5
26 -> 1 : 20
0 -> 12 : 1
5 -> 4 : 14
43 -> 1 : 3
37 -> 43 : 1
25 -> 6 : 1
39 -> 5 : 14
41 -> 6 : 13
9 -> 15 : 20
21 -> 13 : 7
0 -> 9 : 18
30 -> 7 : 20
39 -> 34 : 18
6 -> 15 : 12
31 -> 6 : 8
41 -> 10 : 17
15 -> 33 : 15
43 -> 7 : 18
33 -> 17 : 15
18 -> 31 : 7
36 -> 2 : 11
9 -> 37 : 13
41 -> 42 : 20
34 -> 2 : 17
6 -> 32 : 14
26 -> 20 : 11
41 -> 27 : 16
7 -> 2 : 8
27 -> 22 : 19
10 -> 38 : 7
22 -> 20 : 7
43 -> 29 : 16
13 -> 26 : 20
35 -> 42 : 20
3 -> 25 : 2
21 -> 19 : 3
42 -> 29 : 3
23 -> 2 : 17
8 -> 18 : 8
7 -> 23 : 11
38 -> 23 : 5
28 -> 36 : 19
1 -> 34 : 12
2 -> 13 : 11
30 -> 14 : 17
8 -> 10 : 20
38 -> 16 : 13
30 -> 27 : 3
17 -> 40 : 3
36 -> 5 : 18
26 -> 17 : 9
16 -> 18 : 18
3 -> 4 : 13
14 -> 15 : 19
25 -> 15 : 8
13 -> 15 : 3
10 -> 19 : 20
3 -> 32 : 4
25 -> 26 : 14
21 -> 28 : 13
18 -> 24 : 8
17 -> 35 : 1
10 -> 9 : 11
16 -> 11 : 19
32 -> 21 : 4
43 -> 16 : 15
28 -> 32 : 1
39 -> 16 : 5
14 -> 42 : 5
11 -> 6 : 14
19 -> 34 : 20
28 -> 15 : 20
3 -> 38 : 10
13 -> 9 : 9
25 -> 37 : 11
35 -> 0 : 7
13 -> 11 : 2
40 -> 10 : 17
15 -> 30 : 9
31 -> 43 : 9
11 -> 12 : 1
4 -> 3 : 13
4 -> 5 : 6
35 -> 7 : 13
0 -> 41 : 5
14 -> 23 : 15
0 -> 22 : 20
12 -> 30 : 7
8 -> 0 : 11
30 -> 31 : 15
22 -> 39 : 6
42 -> 34 : 9
7 -> 34 : 5
28 -> 18 : 14
20 -> 14 : 1
0 -> 21 : 4
16 -> 24 : 9
31 -> 29 : 2
19 -> 6 : 12
41 -> 8 : 12
22 -> 1 : 1
28 -> 16 : 8
20 -> 9 : 2
26 -> 18 : 7
41 -> 19 : 19
16 -> 19 : 10
9 -> 1 : 10
29 -> 17 : 3

Find the length of the shortest path from vertex 0 to every vertex (the distance to 0 itself is 0; every vertex is reachable from 0). Give the final answer as a comma-separated list of 44 integers: the distances to vertices 0, 1, ..., 43 in this order.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `0,21,13,12,25,31,15,28,17,18,22,13,1,11,25,14,25,28,25,7,27,4,20,27,33,14,28,11,17,25,8,23,16,29,27,29,36,25,22,26,31,5,25,26` (`list (rel_tol=0)`)

</details>

### Rung 2 — Physics sections (`bench/ladder/rung_2.jsonl`)

| # | ID | Domain | Title | Source | Check | Reference Answer |
|---:|---|---|---|---|---|---|
| 1 | `ladder_rung_2/quantum_mechanics` | `quantum_mechanics` | Number of states in a cubic box | own generator (answer computed by code) | `num (rel_tol=0)` | `4181` |
| 2 | `ladder_rung_2/heat_transfer` | `heat_transfer` | Heat transfer through a composite wall | own generator (answer computed by code) | `list (rel_tol=0.002)` | `6.46571,8.05568` |
| 3 | `ladder_rung_2/waves_acoustics` | `waves_acoustics` | Doppler effect | own generator (answer computed by code) | `list (rel_tol=0.002)` | `723.157,1074.13,346.582,1290.57,641.599,939.167,1138.94,2...` |
| 4 | `ladder_rung_2/mechanics_friction` | `mechanics_friction` | Block on a track with friction | own generator (answer computed by code) | `num (rel_tol=0.002)` | `10.3037` |
| 5 | `ladder_rung_2/atomic_physics` | `atomic_physics` | Wavelengths of hydrogen-like ions | own generator (answer computed by code) | `list (rel_tol=0.002)` | `62.792,30.3756,62.792,60.1375,2.60362,121.502,102.518,207...` |
| 6 | `ladder_rung_2/dc_circuits_mesh` | `dc_circuits_mesh` | Branch current in a ladder circuit | own generator (answer computed by code) | `num (rel_tol=0.002)` | `-0.157767` |
| 7 | `ladder_rung_2/fluid_dynamics` | `fluid_dynamics` | Pressure in a pipeline | own generator (answer computed by code) | `num (rel_tol=0.002)` | `286.243` |
| 8 | `ladder_rung_2/geometric_optics` | `geometric_optics` | Image formation in a thin-lens system | own generator (answer computed by code) | `num (rel_tol=0)` | `-64` |
| 9 | `ladder_rung_2/special_relativity` | `special_relativity` | Relativistic velocity addition | own generator (answer computed by code) | `num (rel_tol=0)` | `1169/1331` |
| 10 | `ladder_rung_2/mechanics` | `mechanics` | TheoremQA problem batch: mechanics | TheoremQA (physics, subfields Kinetics, Classic/Celestial/Fluid mechanics; problem ids in task data) | `list (rel_tol=0.04)` | `7.6,12,1.33,4.15` |

<details>
<summary>Full problem statements (10 tasks)</summary>

#### 1. `ladder_rung_2/quantum_mechanics` — Number of states in a cubic box

**Domain:** `quantum_mechanics` · **Source:** own generator (answer computed by code) · **Generator:** `r2_box_states` (`energy bound E_max in units of E1 (actual value p minus 0..9)=430`, seed `2000`)

```text
A particle is confined in a cubic box with impenetrable walls. Its energy levels are E = (n_x² + n_y² + n_z²)·E1, where n_x, n_y, n_z = 1, 2, 3, … are positive integers and E1 = h²/(8mL²). Every ordered triple (n_x, n_y, n_z) is a distinct quantum state (ignore spin); for example, (1, 1, 2), (1, 2, 1) and (2, 1, 1) are three different states.

How many quantum states have energy E ≤ 429·E1? Give the count as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `4181` (`num (rel_tol=0)`)

#### 2. `ladder_rung_2/heat_transfer` — Heat transfer through a composite wall

**Domain:** `heat_transfer` · **Source:** own generator (answer computed by code) · **Generator:** `r2_composite_wall` (`number of layers N=8`, seed `2000`)

```text
A flat composite wall consists of 8 layers in perfect thermal contact, listed from the inside to the outside:
layer 1: glass wool, thickness 25 mm, thermal conductivity 0.04 W/(m·K)
layer 2: plaster, thickness 280 mm, thermal conductivity 0.5 W/(m·K)
layer 3: gypsum board, thickness 120 mm, thermal conductivity 0.17 W/(m·K)
layer 4: stone, thickness 140 mm, thermal conductivity 2.3 W/(m·K)
layer 5: cork, thickness 30 mm, thermal conductivity 0.043 W/(m·K)
layer 6: concrete, thickness 285 mm, thermal conductivity 1.4 W/(m·K)
layer 7: glass wool, thickness 30 mm, thermal conductivity 0.04 W/(m·K)
layer 8: gypsum board, thickness 70 mm, thermal conductivity 0.17 W/(m·K)

The inside air is at 21 °C with a convective heat-transfer coefficient of 9 W/(m²·K) at the inner surface; the outside air is at -6 °C with a coefficient of 20 W/(m²·K) at the outer surface. Heat flow is steady and one-dimensional (no radiation, no edge effects).

Find (1) the heat flux through the wall in W/m² (from inside to outside) and (2) the temperature in °C at the interface between layer 3 and layer 4. Give both with 4 significant figures, in the form `q, T`.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `6.46571,8.05568` (`list (rel_tol=0.002)`)

#### 3. `ladder_rung_2/waves_acoustics` — Doppler effect

**Domain:** `waves_acoustics` · **Source:** own generator (answer computed by code) · **Generator:** `r2_doppler_cases` (`number of cases K=47`, seed `2000`)

```text
Sound travels in still air at 343 m/s. In each of the following 47 independent situations all motion is along the straight line joining the source, the observer and (if present) the reflector, all speeds are constant, and any reflector re-emits the sound it receives as a moving source.
1. an observer moves at 76 m/s away from a stationary source emitting 929 Hz; frequency heard by the observer.
2. a source emitting 1190 Hz moves at 37 m/s away from a stationary observer; frequency heard by the observer.
3. a stationary source emitting 296 Hz sends sound to a large flat reflector that moves at 27 m/s toward the source; frequency of the reflected sound received back at the source.
4. a stationary source emitting 1021 Hz sends sound to a large flat reflector that moves at 40 m/s toward the source; frequency of the reflected sound received back at the source.
5. a source emitting 578 Hz moves at 34 m/s toward a stationary observer; frequency heard by the observer.
6. a source emitting 805 Hz moves at 49 m/s toward a stationary observer; frequency heard by the observer.
7. a source emitting 1630 Hz moves at 52 m/s away from the observer, and the observer moves at 67 m/s away from the source; frequency heard by the observer.
8. a source emitting 268 Hz moves at 59 m/s toward the observer, and the observer moves at 53 m/s away from the source; frequency heard by the observer.
9. a stationary source emitting 1257 Hz sends sound to a large flat reflector that moves at 77 m/s toward the source; frequency of the reflected sound received back at the source.
10. a source emitting 215 Hz moves at 26 m/s away from the observer, and the observer moves at 5 m/s away from the source; frequency heard by the observer.
11. an observer moves at 51 m/s toward a stationary source emitting 654 Hz; frequency heard by the observer.
12. an observer moves at 14 m/s away from a stationary source emitting 1426 Hz; frequency heard by the observer.
13. a source emitting 1169 Hz moves at 80 m/s away from a stationary observer; frequency heard by the observer.
14. a stationary source emitting 1081 Hz sends sound to a large flat reflector that moves at 12 m/s away from the source; frequency of the reflected sound received back at the source.
15. an observer moves at 50 m/s toward a stationary source emitting 1600 Hz; frequency heard by the observer.
16. a source emitting 1009 Hz moves at 81 m/s toward a stationary observer; frequency heard by the observer.
17. a source emitting 1993 Hz moves at 61 m/s toward a stationary observer; frequency heard by the observer.
18. a source emitting 1084 Hz moves at 50 m/s away from the observer, and the observer moves at 14 m/s toward the source; frequency heard by the observer.
19. an observer moves at 78 m/s away from a stationary source emitting 888 Hz; frequency heard by the observer.
20. an observer moves at 24 m/s toward a stationary source emitting 557 Hz; frequency heard by the observer.
21. an observer moves at 57 m/s toward a stationary source emitting 900 Hz; frequency heard by the observer.
22. a stationary source emitting 1657 Hz sends sound to a large flat reflector that moves at 29 m/s toward the source; frequency of the reflected sound received back at the source.
23. a source emitting 1248 Hz moves at 62 m/s toward the observer, and the observer moves at 60 m/s toward the source; frequency heard by the observer.
24. a stationary source emitting 589 Hz sends sound to a large flat reflector that moves at 88 m/s away from the source; frequency of the reflected sound received back at the source.
25. an observer moves at 12 m/s away from a stationary source emitting 1332 Hz; frequency heard by the observer.
26. a stationary source emitting 475 Hz sends sound to a large flat reflector that moves at 30 m/s toward the source; frequency of the reflected sound received back at the source.
27. an observer moves at 19 m/s toward a stationary source emitting 1146 Hz; frequency heard by the observer.
28. a stationary source emitting 1387 Hz sends sound to a large flat reflector that moves at 44 m/s away from the source; frequency of the reflected sound received back at the source.
29. an observer moves at 20 m/s away from a stationary source emitting 1195 Hz; frequency heard by the observer.
30. an observer moves at 19 m/s away from a stationary source emitting 1207 Hz; frequency heard by the observer.
31. a source emitting 958 Hz moves at 17 m/s toward a stationary observer; frequency heard by the observer.
32. a source emitting 801 Hz moves at 56 m/s away from the observer, and the observer moves at 12 m/s toward the source; frequency heard by the observer.
33. an observer moves at 28 m/s toward a stationary source emitting 819 Hz; frequency heard by the observer.
34. an observer moves at 44 m/s away from a stationary source emitting 820 Hz; frequency heard by the observer.
35. an observer moves at 12 m/s away from a stationary source emitting 1902 Hz; frequency heard by the observer.
36. a source emitting 525 Hz moves at 20 m/s toward the observer, and the observer moves at 57 m/s toward the source; frequency heard by the observer.
37. a source emitting 1677 Hz moves at 36 m/s away from a stationary observer; frequency heard by the observer.
38. a source emitting 986 Hz moves at 17 m/s toward a stationary observer; frequency heard by the observer.
39. an observer moves at 51 m/s away from a stationary source emitting 422 Hz; frequency heard by the observer.
40. a source emitting 806 Hz moves at 57 m/s away from the observer, and the observer moves at 55 m/s toward the source; frequency heard by the observer.
41. a source emitting 1192 Hz moves at 8 m/s away from a stationary observer; frequency heard by the observer.
42. a source emitting 544 Hz moves at 32 m/s toward a stationary observer; frequency heard by the observer.
43. a stationary source emitting 1542 Hz sends sound to a large flat reflector that moves at 83 m/s away from the source; frequency of the reflected sound received back at the source.
44. a source emitting 892 Hz moves at 57 m/s away from a stationary observer; frequency heard by the observer.
45. a stationary source emitting 549 Hz sends sound to a large flat reflector that moves at 47 m/s toward the source; frequency of the reflected sound received back at the source.
46. an observer moves at 21 m/s away from a stationary source emitting 1499 Hz; frequency heard by the observer.
47. a source emitting 1731 Hz moves at 19 m/s toward the observer, and the observer moves at 37 m/s toward the source; frequency heard by the observer.

Give the 47 requested frequencies in Hz, each with 4 significant figures, in the order listed, as plain decimal numbers separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `723.157,1074.13,346.582,1290.57,641.599,939.167,1138.94,273.662,1984.74,196.938,751.242,1367.8,947.913,1007.92,1833.24,1320.94,2424.11,984.702,686.064,595.974,1049.56,1963.07,1789.84,348.48,1285.4,566.054,1209.48,1071.61,1125.32,1140.14,1007.96,712.669,885.857,714.81,1835.46,650.155,1517.71,1037.42,359.254,801.97,1164.83,599.974,941.127,764.89,723.345,1407.22,2030.19` (`list (rel_tol=0.002)`)

#### 4. `ladder_rung_2/mechanics_friction` — Block on a track with friction

**Domain:** `mechanics_friction` · **Source:** own generator (answer computed by code) · **Generator:** `r2_friction_track` (`number of segments N=19`, seed `2000`)

```text
A small block starts at the beginning of segment 1 with speed 12 m/s and slides along a track made of 19 consecutive straight segments (in the direction of motion):
1. downhill incline at 14° to the horizontal, length 5.8 m (measured along the surface), kinetic friction coefficient μ = 0.19
2. downhill incline at 7° to the horizontal, length 8.6 m (measured along the surface), kinetic friction coefficient μ = 0.10
3. horizontal, length 7.4 m (measured along the surface), kinetic friction coefficient μ = 0.15
4. downhill incline at 30° to the horizontal, length 3.1 m (measured along the surface), kinetic friction coefficient μ = 0.24
5. downhill incline at 29° to the horizontal, length 5.0 m (measured along the surface), kinetic friction coefficient μ = 0.11
6. downhill incline at 27° to the horizontal, length 6.6 m (measured along the surface), kinetic friction coefficient μ = 0.38
7. downhill incline at 28° to the horizontal, length 3.2 m (measured along the surface), kinetic friction coefficient μ = 0.36
8. horizontal, length 4.4 m (measured along the surface), kinetic friction coefficient μ = 0.22
9. downhill incline at 32° to the horizontal, length 6.6 m (measured along the surface), kinetic friction coefficient μ = 0.34
10. downhill incline at 20° to the horizontal, length 11.5 m (measured along the surface), kinetic friction coefficient μ = 0.26
11. horizontal, length 9.4 m (measured along the surface), kinetic friction coefficient μ = 0.15
12. downhill incline at 30° to the horizontal, length 3.9 m (measured along the surface), kinetic friction coefficient μ = 0.13
13. downhill incline at 11° to the horizontal, length 10.9 m (measured along the surface), kinetic friction coefficient μ = 0.38
14. horizontal, length 6.6 m (measured along the surface), kinetic friction coefficient μ = 0.23
15. downhill incline at 33° to the horizontal, length 3.6 m (measured along the surface), kinetic friction coefficient μ = 0.14
16. uphill incline at 23° to the horizontal, length 11.0 m (measured along the surface), kinetic friction coefficient μ = 0.14
17. downhill incline at 20° to the horizontal, length 10.9 m (measured along the surface), kinetic friction coefficient μ = 0.16
18. downhill incline at 25° to the horizontal, length 5.4 m (measured along the surface), kinetic friction coefficient μ = 0.35
19. uphill incline at 25° to the horizontal, length 3.6 m (measured along the surface), kinetic friction coefficient μ = 0.23

"Uphill" means the block moves up the incline, "downhill" means it moves down. The block stays in contact with the surface, passes every junction without any loss of speed, and there is no air resistance. Use g = 9.8 m/s². It is guaranteed that the block never stops on the track.

Find the speed of the block at the end of the last segment, in m/s, with 4 significant figures.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `10.3037` (`num (rel_tol=0.002)`)

#### 5. `ladder_rung_2/atomic_physics` — Wavelengths of hydrogen-like ions

**Domain:** `atomic_physics` · **Source:** own generator (answer computed by code) · **Generator:** `r2_hydrogenlike_lines` (`number of transitions K=35`, seed `2000`)

```text
For each of the following 35 transitions in a hydrogen-like ion (one electron, nuclear charge Z), find the wavelength of the emitted photon. Use the Rydberg formula 1/λ = R·Z²·(1/n_f² − 1/n_i²) with R = 1.0973731568·10^7 m⁻¹ (infinitely heavy nucleus; ignore reduced-mass, fine-structure and all other corrections).

1. Z = 4, transition n = 7 → n = 3
2. Z = 6, transition n = 6 → n = 3
3. Z = 4, transition n = 7 → n = 3
4. Z = 6, transition n = 7 → n = 4
5. Z = 6, transition n = 6 → n = 1
6. Z = 3, transition n = 6 → n = 3
7. Z = 1, transition n = 3 → n = 1
8. Z = 6, transition n = 6 → n = 5
9. Z = 8, transition n = 11 → n = 5
10. Z = 3, transition n = 7 → n = 2
11. Z = 7, transition n = 8 → n = 3
12. Z = 2, transition n = 5 → n = 4
13. Z = 1, transition n = 6 → n = 4
14. Z = 6, transition n = 8 → n = 2
15. Z = 7, transition n = 7 → n = 2
16. Z = 8, transition n = 7 → n = 2
17. Z = 4, transition n = 6 → n = 4
18. Z = 1, transition n = 10 → n = 4
19. Z = 5, transition n = 4 → n = 1
20. Z = 3, transition n = 10 → n = 4
21. Z = 1, transition n = 6 → n = 4
22. Z = 6, transition n = 7 → n = 4
23. Z = 8, transition n = 9 → n = 5
24. Z = 2, transition n = 7 → n = 4
25. Z = 7, transition n = 8 → n = 5
26. Z = 2, transition n = 4 → n = 1
27. Z = 4, transition n = 5 → n = 3
28. Z = 1, transition n = 10 → n = 5
29. Z = 6, transition n = 10 → n = 5
30. Z = 3, transition n = 3 → n = 1
31. Z = 7, transition n = 8 → n = 2
32. Z = 4, transition n = 6 → n = 4
33. Z = 6, transition n = 4 → n = 3
34. Z = 7, transition n = 7 → n = 2
35. Z = 6, transition n = 8 → n = 3

Give the 35 wavelengths in nanometres, each with 4 significant figures, in the order listed, as plain decimal numbers (no units, no exponent notation, no thousands separators) separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `62.792,30.3756,62.792,60.1375,2.60362,121.502,102.518,207.106,44.8663,44.1008,19.4764,1012.52,2624.45,10.8002,8.10015,6.20168,164.028,1735.75,3.88807,192.861,2624.45,60.1375,51.4876,541.237,76.2966,24.3005,80.0918,3037.56,84.3766,11.3908,7.93484,164.028,52.0724,8.10015,26.5096` (`list (rel_tol=0.002)`)

#### 6. `ladder_rung_2/dc_circuits_mesh` — Branch current in a ladder circuit

**Domain:** `dc_circuits_mesh` · **Source:** own generator (answer computed by code) · **Generator:** `r2_ladder_mesh` (`number of loops N=4`, seed `2000`)

```text
A planar ladder network has 4 loops. Its top row consists of nodes A0, A1, …, A4; at the bottom there is a single common wire G of zero resistance. Neighbouring top nodes are joined by resistors, and every top node Ai is joined to G by a vertical branch i. The elements are:
- branch 0, from A0 down to G: resistor 14 Ω (no battery)
- between A0 and A1: resistor 13 Ω
- branch 1, from A1 down to G: resistor 1 Ω (no battery)
- between A1 and A2: resistor 2 Ω
- branch 2, from A2 down to G: resistor 4 Ω in series with an ideal battery of EMF 8 V whose positive terminal faces G
- between A2 and A3: resistor 13 Ω
- branch 3, from A3 down to G: resistor 20 Ω (no battery)
- between A3 and A4: resistor 5 Ω
- branch 4, from A4 down to G: resistor 1 Ω in series with an ideal battery of EMF 4 V whose positive terminal faces G

All batteries are ideal (no internal resistance). Find the current in branch 3, counted positive when it flows from A3 through the branch down to G (negative if it flows from G up to A3). Give the value in amperes with 4 significant figures, including its sign.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-0.157767` (`num (rel_tol=0.002)`)

#### 7. `ladder_rung_2/fluid_dynamics` — Pressure in a pipeline

**Domain:** `fluid_dynamics` · **Source:** own generator (answer computed by code) · **Generator:** `r2_pipeline_bernoulli` (`number of sections N=6`, seed `2001`)

```text
Water (density 1000 kg/m³, incompressible) flows steadily at a volume flow rate of 7 L/s through a pipeline of 6 sections connected one after another:
section 1: cross-section 123 cm², centreline elevation 11.2 m; loss coefficient of the connection to section 2: K = 0.2
section 2: cross-section 80 cm², centreline elevation 9.5 m; loss coefficient of the connection to section 3: K = 1.3
section 3: cross-section 17 cm², centreline elevation 11.8 m; loss coefficient of the connection to section 4: K = 0.4
section 4: cross-section 44 cm², centreline elevation 18.2 m; loss coefficient of the connection to section 5: K = 0.8
section 5: cross-section 44 cm², centreline elevation 23.0 m; loss coefficient of the connection to section 6: K = 1.2
section 6: cross-section 129 cm², centreline elevation 19.6 m

In every section the speed is uniform over the cross-section (v = Q/A). Between section i and section i + 1 the flow loses pressure Δp_loss = K·ρ·v_i²/2, where v_i is the speed in the upstream section i; otherwise the Bernoulli equation holds: p + ρv²/2 + ρgz is conserved. Use g = 9.8 m/s². The absolute pressure in section 1 is 375 kPa.

Find the absolute pressure in section 6, in kPa, with 4 significant figures.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `286.243` (`num (rel_tol=0.002)`)

#### 8. `ladder_rung_2/geometric_optics` — Image formation in a thin-lens system

**Domain:** `geometric_optics` · **Source:** own generator (answer computed by code) · **Generator:** `r2_thin_lenses` (`number of lenses N=100`, seed `2001`)

```text
A coaxial optical system consists of 100 thin lenses in air, numbered 1 to 100 in the direction of light propagation (left to right). A point object is on the axis 21 cm to the left of lens 1.

lens 1: f = 28 cm; distance from lens 1 to lens 2: 14 cm
lens 2: f = 49 cm; distance from lens 2 to lens 3: 38 cm
lens 3: f = 20 cm; distance from lens 3 to lens 4: 25 cm
lens 4: f = 6 cm; distance from lens 4 to lens 5: 50 cm
lens 5: f = -14 cm; distance from lens 5 to lens 6: 44 cm
lens 6: f = -27 cm; distance from lens 6 to lens 7: 39 cm
lens 7: f = 38 cm; distance from lens 7 to lens 8: 10 cm
lens 8: f = -40 cm; distance from lens 8 to lens 9: 9 cm
lens 9: f = 37 cm; distance from lens 9 to lens 10: 30 cm
lens 10: f = -22 cm; distance from lens 10 to lens 11: 48 cm
lens 11: f = 46 cm; distance from lens 11 to lens 12: 14 cm
lens 12: f = -39 cm; distance from lens 12 to lens 13: 30 cm
lens 13: f = 27 cm; distance from lens 13 to lens 14: 6 cm
lens 14: f = 45 cm; distance from lens 14 to lens 15: 28 cm
lens 15: f = 9 cm; distance from lens 15 to lens 16: 44 cm
lens 16: f = 46 cm; distance from lens 16 to lens 17: 33 cm
lens 17: f = -40 cm; distance from lens 17 to lens 18: 8 cm
lens 18: f = 32 cm; distance from lens 18 to lens 19: 44 cm
lens 19: f = 38 cm; distance from lens 19 to lens 20: 43 cm
lens 20: f = -22 cm; distance from lens 20 to lens 21: 26 cm
lens 21: f = 46 cm; distance from lens 21 to lens 22: 29 cm
lens 22: f = -36 cm; distance from lens 22 to lens 23: 6 cm
lens 23: f = -60 cm; distance from lens 23 to lens 24: 41 cm
lens 24: f = -44 cm; distance from lens 24 to lens 25: 26 cm
lens 25: f = 18 cm; distance from lens 25 to lens 26: 49 cm
lens 26: f = 18 cm; distance from lens 26 to lens 27: 31 cm
lens 27: f = -34 cm; distance from lens 27 to lens 28: 50 cm
lens 28: f = 59 cm; distance from lens 28 to lens 29: 24 cm
lens 29: f = -47 cm; distance from lens 29 to lens 30: 46 cm
lens 30: f = 40 cm; distance from lens 30 to lens 31: 34 cm
lens 31: f = 22 cm; distance from lens 31 to lens 32: 6 cm
lens 32: f = -6 cm; distance from lens 32 to lens 33: 22 cm
lens 33: f = -40 cm; distance from lens 33 to lens 34: 30 cm
lens 34: f = 60 cm; distance from lens 34 to lens 35: 46 cm
lens 35: f = 38 cm; distance from lens 35 to lens 36: 20 cm
lens 36: f = -24 cm; distance from lens 36 to lens 37: 23 cm
lens 37: f = 40 cm; distance from lens 37 to lens 38: 30 cm
lens 38: f = -37 cm; distance from lens 38 to lens 39: 32 cm
lens 39: f = 53 cm; distance from lens 39 to lens 40: 49 cm
lens 40: f = -38 cm; distance from lens 40 to lens 41: 18 cm
lens 41: f = 11 cm; distance from lens 41 to lens 42: 16 cm
lens 42: f = 6 cm; distance from lens 42 to lens 43: 8 cm
lens 43: f = 36 cm; distance from lens 43 to lens 44: 13 cm
lens 44: f = -58 cm; distance from lens 44 to lens 45: 16 cm
lens 45: f = 30 cm; distance from lens 45 to lens 46: 20 cm
lens 46: f = -21 cm; distance from lens 46 to lens 47: 14 cm
lens 47: f = -44 cm; distance from lens 47 to lens 48: 29 cm
lens 48: f = 34 cm; distance from lens 48 to lens 49: 50 cm
lens 49: f = 52 cm; distance from lens 49 to lens 50: 12 cm
lens 50: f = 35 cm; distance from lens 50 to lens 51: 5 cm
lens 51: f = -6 cm; distance from lens 51 to lens 52: 8 cm
lens 52: f = -11 cm; distance from lens 52 to lens 53: 34 cm
lens 53: f = 7 cm; distance from lens 53 to lens 54: 42 cm
lens 54: f = 17 cm; distance from lens 54 to lens 55: 24 cm
lens 55: f = -20 cm; distance from lens 55 to lens 56: 34 cm
lens 56: f = 7 cm; distance from lens 56 to lens 57: 37 cm
lens 57: f = 46 cm; distance from lens 57 to lens 58: 5 cm
lens 58: f = 34 cm; distance from lens 58 to lens 59: 37 cm
lens 59: f = -40 cm; distance from lens 59 to lens 60: 46 cm
lens 60: f = 50 cm; distance from lens 60 to lens 61: 20 cm
lens 61: f = -30 cm; distance from lens 61 to lens 62: 9 cm
lens 62: f = 30 cm; distance from lens 62 to lens 63: 25 cm
lens 63: f = -20 cm; distance from lens 63 to lens 64: 12 cm
lens 64: f = 56 cm; distance from lens 64 to lens 65: 28 cm
lens 65: f = -21 cm; distance from lens 65 to lens 66: 46 cm
lens 66: f = 37 cm; distance from lens 66 to lens 67: 11 cm
lens 67: f = -36 cm; distance from lens 67 to lens 68: 33 cm
lens 68: f = 36 cm; distance from lens 68 to lens 69: 37 cm
lens 69: f = -18 cm; distance from lens 69 to lens 70: 14 cm
lens 70: f = -38 cm; distance from lens 70 to lens 71: 36 cm
lens 71: f = 56 cm; distance from lens 71 to lens 72: 47 cm
lens 72: f = -40 cm; distance from lens 72 to lens 73: 39 cm
lens 73: f = -26 cm; distance from lens 73 to lens 74: 7 cm
lens 74: f = 58 cm; distance from lens 74 to lens 75: 6 cm
lens 75: f = 32 cm; distance from lens 75 to lens 76: 40 cm
lens 76: f = -56 cm; distance from lens 76 to lens 77: 6 cm
lens 77: f = -18 cm; distance from lens 77 to lens 78: 46 cm
lens 78: f = 41 cm; distance from lens 78 to lens 79: 26 cm
lens 79: f = -28 cm; distance from lens 79 to lens 80: 24 cm
lens 80: f = 16 cm; distance from lens 80 to lens 81: 16 cm
lens 81: f = -8 cm; distance from lens 81 to lens 82: 26 cm
lens 82: f = 6 cm; distance from lens 82 to lens 83: 32 cm
lens 83: f = 46 cm; distance from lens 83 to lens 84: 18 cm
lens 84: f = 32 cm; distance from lens 84 to lens 85: 34 cm
lens 85: f = 6 cm; distance from lens 85 to lens 86: 18 cm
lens 86: f = 26 cm; distance from lens 86 to lens 87: 12 cm
lens 87: f = -38 cm; distance from lens 87 to lens 88: 41 cm
lens 88: f = 36 cm; distance from lens 88 to lens 89: 24 cm
lens 89: f = -22 cm; distance from lens 89 to lens 90: 15 cm
lens 90: f = 16 cm; distance from lens 90 to lens 91: 33 cm
lens 91: f = 6 cm; distance from lens 91 to lens 92: 23 cm
lens 92: f = -20 cm; distance from lens 92 to lens 93: 8 cm
lens 93: f = -6 cm; distance from lens 93 to lens 94: 42 cm
lens 94: f = 23 cm; distance from lens 94 to lens 95: 26 cm
lens 95: f = 20 cm; distance from lens 95 to lens 96: 7 cm
lens 96: f = -6 cm; distance from lens 96 to lens 97: 10 cm
lens 97: f = 5 cm; distance from lens 97 to lens 98: 46 cm
lens 98: f = -33 cm; distance from lens 98 to lens 99: 28 cm
lens 99: f = 30 cm; distance from lens 99 to lens 100: 11 cm
lens 100: f = -32 cm

Sign convention: for every lens use 1/s + 1/s' = 1/f, with f > 0 for a converging and f < 0 for a diverging lens; s is the object distance, positive when the object is to the left of the lens (real object) and negative when it is to the right of the lens (virtual object, i.e. the light arrives converging toward a point behind the lens); s' is the image distance, positive when the image is to the right of the lens (real) and negative when it is to the left (virtual). The image formed by each lens is the object for the next lens (if that image lies beyond the next lens, it is a virtual object for it); ignore apertures and aberrations.

Find the position of the final image formed by lens 100: its signed distance from lens 100 in cm (positive if it is to the right of lens 100, negative if to the left). Give the exact value as an integer or a reduced fraction.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-64` (`num (rel_tol=0)`)

#### 9. `ladder_rung_2/special_relativity` — Relativistic velocity addition

**Domain:** `special_relativity` · **Source:** own generator (answer computed by code) · **Generator:** `r2_velocity_addition` (`number of frames N=70`, seed `2000`)

```text
Inertial frames S0, S1, …, S70 have parallel axes and move along their common x-axis. The velocity of each frame relative to the previous one is given in units of c (positive = along +x):
S1 relative to S0: -3/7
S2 relative to S1: -3/7
S3 relative to S2: -5/7
S4 relative to S3: -1/4
S5 relative to S4: 3/5
S6 relative to S5: -5/13
S7 relative to S6: 3/11
S8 relative to S7: -1/11
S9 relative to S8: -1/6
S10 relative to S9: -5/7
S11 relative to S10: 1/6
S12 relative to S11: -1/2
S13 relative to S12: 5/13
S14 relative to S13: 5/13
S15 relative to S14: 3/11
S16 relative to S15: 1/4
S17 relative to S16: -1/11
S18 relative to S17: 1/5
S19 relative to S18: -1/3
S20 relative to S19: 2/3
S21 relative to S20: 1/4
S22 relative to S21: 3/5
S23 relative to S22: -1/5
S24 relative to S23: -3/7
S25 relative to S24: 5/7
S26 relative to S25: 1/9
S27 relative to S26: 1/4
S28 relative to S27: -1/4
S29 relative to S28: -2/5
S30 relative to S29: 3/11
S31 relative to S30: 5/13
S32 relative to S31: -3/11
S33 relative to S32: -3/7
S34 relative to S33: 1/6
S35 relative to S34: 1/4
S36 relative to S35: -3/7
S37 relative to S36: 3/11
S38 relative to S37: 1/3
S39 relative to S38: -3/7
S40 relative to S39: -5/7
S41 relative to S40: 3/7
S42 relative to S41: 1/2
S43 relative to S42: 1/7
S44 relative to S43: 1/5
S45 relative to S44: -1/3
S46 relative to S45: -3/7
S47 relative to S46: -1/6
S48 relative to S47: -5/13
S49 relative to S48: -1/11
S50 relative to S49: 5/13
S51 relative to S50: -1/6
S52 relative to S51: 1/3
S53 relative to S52: -1/11
S54 relative to S53: -1/3
S55 relative to S54: 1/7
S56 relative to S55: 1/6
S57 relative to S56: 2/3
S58 relative to S57: -2/5
S59 relative to S58: -1/7
S60 relative to S59: 1/7
S61 relative to S60: -1/6
S62 relative to S61: -1/5
S63 relative to S62: -1/7
S64 relative to S63: 1/7
S65 relative to S64: 1/7
S66 relative to S65: -3/7
S67 relative to S66: 5/7
S68 relative to S67: 1/3
S69 relative to S68: 1/3
S70 relative to S69: 2/3

Using special relativity, find the velocity of frame S70 relative to S0, in units of c. Give the exact value as a reduced fraction p/q with its sign.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `1169/1331` (`num (rel_tol=0)`)

#### 10. `ladder_rung_2/mechanics` — TheoremQA problem batch: mechanics

**Domain:** `mechanics` · **Source:** TheoremQA (physics, subfields Kinetics, Classic/Celestial/Fluid mechanics; problem ids in task data) · **Generator:** `r2d_tqa_mechanics` (`number of problems in the bundle p=4`, seed `2000`)

```text
Below are 4 independent physics problems on mechanics (kinematics, dynamics, gravitation, fluids). Solve each of them.

Problem 1.
Incompressible oil of density 850 kg/m^3 is pumped through a cylindrical pipe at a rate of 9.5 liters per second. The second section of the pipe has a diameter of 4.0 cm. What are the flow speed in that section? (Unit: m/s)
[Answer unit: m/s]

Problem 2.
Passengers on a carnival ride move at constant speed in a horizontal circle of radius 5.0 m, making a complete circle in 4.0 s. What is their acceleration? (Unit: m/s^2))
[Answer unit: m/s^2]

Problem 3.
The mass of one of the small spheres of a Cavendish balance is 0.0100 kg, the mass of the nearest large sphere is 0.500 kg, and the center-to-center distance between them is 0.0500 m. Assuming the gravitational force on each sphere due to the other is $X * 10^{-10}$ N, what is X?
[Answer unit: give the number X]

Problem 4.
The asteroid Pallas has an orbital period of 4.62 years and an orbital eccentricity of 0.233. Find the semi-major axis of its orbit. (Unit: 10^11 m)
[Answer unit: units of 10^11 m]

Give the final answer as a comma-separated list of 4 numbers, one per problem in order (Problem 1 first). Write each number as a plain decimal or in e-notation (e.g. 6.2e-5), without units and without thousands separators.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `7.6,12,1.33,4.15` (`list (rel_tol=0.04)`)

</details>

### Rung 3 — Linear algebra types (`bench/ladder/rung_3.jsonl`)

| # | ID | Domain | Title | Source | Check | Reference Answer |
|---:|---|---|---|---|---|---|
| 1 | `ladder_rung_3/determinant` | `determinant` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-31388` |
| 2 | `ladder_rung_3/change_of_basis` | `change_of_basis` | Operator matrix in a new basis | own generator (answer computed by code) | `list (rel_tol=0)` | `-1, -2, -2, -6, 3, 2, 12, 8, 25, 27, 6, 11, -16, -9, -25,...` |
| 3 | `ladder_rung_3/jordan_form` | `jordan_form` | Jordan normal form | own generator (answer computed by code) | `list (rel_tol=0)` | `1, 4, 1, 2, 1, 1` |
| 4 | `ladder_rung_3/lu` | `lu` | LU decomposition | own generator (answer computed by code) | `list (rel_tol=0)` | `2, 0, 2, -1, -1, 1, -2, -2, -2, 1, -1, -2, 2, -2, 1, 2, 1...` |
| 5 | `ladder_rung_3/null_space` | `null_space` | Basis of the matrix null space | own generator (answer computed by code) | `list (rel_tol=0)` | `3, -3, -1, 1, 0, 0, 0, 0, 0, 0, -1, -2, 1, 0, 2, 1, 0, 0,...` |
| 6 | `ladder_rung_3/matrix_power` | `matrix_power` | Matrix power | own generator (answer computed by code) | `list (rel_tol=0)` | `-24, -34, -8, 30, -2, -8, -15, 22, -12, -32, -16, 8, -4, ...` |
| 7 | `ladder_rung_3/projection` | `projection` | Orthogonal projection onto a subspace | own generator (answer computed by code) | `list (rel_tol=0)` | `-14/15, -46/15, 71/15, 34/15, -2, 11/5, -1/15, -4/15` |
| 8 | `ladder_rung_3/rref` | `rref` | Reduced row echelon form | own generator (answer computed by code) | `list (rel_tol=0)` | `1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, -2, 0, 0, 0, 0,...` |
| 9 | `ladder_rung_3/linear_system` | `linear_system` | Solving a system of linear equations | own generator (answer computed by code) | `list (rel_tol=0)` | `3, -47, -21, 22, 9/2, -8, 13, -3, 6, -10` |
| 10 | `ladder_rung_3/power_traces` | `power_traces` | Traces of matrix powers | own generator (answer computed by code) | `list (rel_tol=0)` | `-1, -11, 59, 121` |

<details>
<summary>Full problem statements (10 tasks)</summary>

#### 1. `ladder_rung_3/determinant` — Determinant of an integer matrix

**Domain:** `determinant` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `3000`)

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[ -3   3   4  -2   2  -4 ]
[  4  -1  -3  -2  -4  -3 ]
[  1   4  -4   2  -4  -1 ]
[ -3   0   3   2  -2  -4 ]
[ -4   0   3   0  -4  -1 ]
[  0   1   4   2  -4   3 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-31388` (`num (rel_tol=0)`)

#### 2. `ladder_rung_3/change_of_basis` — Operator matrix in a new basis

**Domain:** `change_of_basis` · **Source:** own generator (answer computed by code) · **Generator:** `r3_change_basis` (`matrix size n=6`, seed `3000`)

```text
A linear operator on R^6 has the matrix A in the standard basis. The columns of the matrix B form a new basis (det B = ±1).

A =
[  3   0   0   3  -2  -3 ]
[ -1   0   0  -4  -2   0 ]
[  3   0   0  -1   4   0 ]
[  0   4   0   0   2   0 ]
[  0   4   4   0  -2  -3 ]
[  0   0   1   0   0   1 ]

B =
[  1   0   1   1   1   1 ]
[  1   1   2   2   0   0 ]
[ -1  -1  -3  -2  -1  -1 ]
[  1   0   2   2   1   2 ]
[  1   1   3   3   1   1 ]
[ -1  -1  -1  -1   0   0 ]

Find the matrix of the operator in the new basis, C = B⁻¹·A·B. Give all 36 entries of C row by row (first row left to right, then the second row, and so on) as one comma-separated list of integers.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-1, -2, -2, -6, 3, 2, 12, 8, 25, 27, 6, 11, -16, -9, -25, -28, -8, -11, 7, 5, 6, 10, 0, -1, 9, -2, 0, 4, 3, 10, 8, 9, 27, 26, 6, 7` (`list (rel_tol=0)`)

#### 3. `ladder_rung_3/jordan_form` — Jordan normal form

**Domain:** `jordan_form` · **Source:** own generator (answer computed by code) · **Generator:** `r3_jordan` (`matrix size n=7`, seed `3000`)

```text
Consider the following 7×7 integer matrix A. Its only eigenvalue is 1.

A =
[  3   3   1  -5   0  -3   4 ]
[  1   2   1   1   0   1  -1 ]
[ -4  -6  -1   7  -1   4  -5 ]
[  2   1   3   1  -2   1   1 ]
[ -2  -4   0   3  -1   2  -1 ]
[  1   2   0  -3   1  -1   2 ]
[  3   3   3  -3  -1  -1   4 ]

Determine the Jordan normal form of A. Describe every Jordan block by the pair (eigenvalue, block size). Order the blocks by eigenvalue in increasing order and, for equal eigenvalues, by block size in decreasing order, and write all pairs one after another as one comma-separated list of integers λ, size, λ, size, … (for example, blocks J_2(−1), J_1(−1), J_3(4) give −1, 2, −1, 1, 4, 3).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `1, 4, 1, 2, 1, 1` (`list (rel_tol=0)`)

#### 4. `ladder_rung_3/lu` — LU decomposition

**Domain:** `lu` · **Source:** own generator (answer computed by code) · **Generator:** `r3_lu` (`matrix size n=10`, seed `3000`)

```text
Consider the following 10×10 integer matrix A.

A =
[   3   -2   -2    0    3    1    1   -2   -2    2 ]
[   6   -1   -2    3    4    2    2   -6   -3    1 ]
[   0    6    7    5   -3    2    0   -6    1   -6 ]
[  -3   -1    3   -6    3    0   -2   -1    2   -2 ]
[  -6   -2   -6   -6   -3   -4   -2    6    9   -2 ]
[  -3   -4    4   -4   -5    7    1    6   -1    6 ]
[   6   -1   -2    5    1    2    4    0   -5    1 ]
[  -6   10    8    8  -17    6   -2  -10   15   -5 ]
[  -3   -1   -3    2   -8   -1    1   12    0    7 ]
[   0   -3   -8    3   -6   -2   -2   12   -1   10 ]

Find the LU decomposition A = LU without pivoting (no row exchanges), where L is unit lower-triangular (ones on the diagonal) and U is upper-triangular; it exists and is unique, and all entries of L and U are integers. Give, as one comma-separated list of integers: first the entries of L strictly below the diagonal row by row (L21; L31, L32; L41, L42, L43; …), then the entries of U on and above the diagonal row by row (U11, U12, …, U1n; U22, …, U2n; …; Unn).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `2, 0, 2, -1, -1, 1, -2, -2, -2, 1, -1, -2, 2, -2, 1, 2, 1, 0, -1, 0, 1, -2, 2, 0, -1, 2, -1, -2, -1, -1, -1, -2, 0, 0, 0, 0, 0, -1, -2, -2, 0, 0, -2, -2, 2, 3, -2, -2, 0, 3, 1, 1, -2, -2, 2, 3, 2, 3, -2, 0, 0, -2, 1, -3, 3, -1, 1, 2, 0, -2, -1, 0, -2, 3, -1, -1, -3, 2, -3, -2, 3, 1, -3, 3, -1, -1, -1, 1, 2, -3, 2, 2, -2, 0, -2, 3, 1, 2, 0, 3` (`list (rel_tol=0)`)

#### 5. `ladder_rung_3/null_space` — Basis of the matrix null space

**Domain:** `null_space` · **Source:** own generator (answer computed by code) · **Generator:** `r3_nullspace` (`number of columns n=10`, seed `3000`)

```text
Consider the following 9×10 integer matrix A.

A =
[  -1   -1   -1   -1   -1    0   -1   -6   -1    1 ]
[   1    2    2    5    0    3    0   -3    2    0 ]
[   0    1    2    5   -2    4    0  -12    0    2 ]
[   1    2    3    6    0    2    2    0    1    1 ]
[   0    1    0    3    0    2   -1   -3    1   -1 ]
[  -1    0    1    4   -2    2    1   -9   -1    1 ]
[   1    1    1    1    2   -2    3   15   -1    0 ]
[  -1    0   -1    2   -1    2   -2   -9    1    0 ]
[   1    0   -1   -4    2   -2   -1    9    2   -2 ]

Find the canonical basis of the null space {x : A x = 0}: take the free variables of the reduced row echelon form of A; for each free variable x_f build the solution with x_f = 1 and all other free variables 0. List these basis vectors in order of increasing free-variable index f, and write each vector as its n entries x_1, …, x_n. Give all vectors one after another as one comma-separated list of integers (k·n numbers for a k-dimensional null space).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `3, -3, -1, 1, 0, 0, 0, 0, 0, 0, -1, -2, 1, 0, 2, 1, 0, 0, 0, 0, -3, 0, 3, 0, -3, 0, -3, 1, 0, 0` (`list (rel_tol=0)`)

#### 6. `ladder_rung_3/matrix_power` — Matrix power

**Domain:** `matrix_power` · **Source:** own generator (answer computed by code) · **Generator:** `r3_power` (`matrix size n (power 4)=7`, seed `3000`)

```text
Consider the following 7×7 integer matrix A.

A =
[  0   2   0   0   0   0   1 ]
[  0   0   0   0   0   2  -2 ]
[  0   1   2  -1   0  -2  -1 ]
[  1   2  -2  -1   1   0   0 ]
[  1  -2  -2   0   0   0   0 ]
[ -2   0   0   2   0   0  -1 ]
[  1   2   0   1  -1  -2  -1 ]

Compute the matrix power A^4 = A·A·A·A. Give all 49 entries of A^4 row by row (first row left to right, then the second row, and so on) as one comma-separated list of integers.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-24, -34, -8, 30, -2, -8, -15, 22, -12, -32, -16, 8, -4, 38, 23, 20, 60, -50, -2, -58, -10, 21, -8, -64, 5, 11, 18, -14, 13, 28, -32, -12, 12, 58, 2, 4, 22, -32, 18, 2, -32, 21, -15, 2, -8, -21, 29, -14, -1` (`list (rel_tol=0)`)

#### 7. `ladder_rung_3/projection` — Orthogonal projection onto a subspace

**Domain:** `projection` · **Source:** own generator (answer computed by code) · **Generator:** `r3_projection` (`number of spanning vectors k (in R^(k+2))=6`, seed `3000`)

```text
In R^8 with the standard dot product, let W be the subspace spanned by the 6 linearly independent vectors

w1 = (-1, -1, 1, 1, 0, 1, -1, 1)
w2 = (0, 0, 0, 1, -1, 0, 0, 1)
w3 = (-2, -1, 2, 0, 2, 1, -2, -1)
w4 = (0, 0, 0, 0, 1, 1, -1, 1)
w5 = (-1, 0, 1, 0, 0, 0, -1, -1)
w6 = (3, 1, -2, 1, -1, 0, 2, 3)

and let

b = (1, -5, 4, 3, -2, 1, -2, -1)

Compute the orthogonal projection of b onto W. Give its 8 coordinates as one comma-separated list of exact numbers (integers or exact fractions a/b where needed).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-14/15, -46/15, 71/15, 34/15, -2, 11/5, -1/15, -4/15` (`list (rel_tol=0)`)

#### 8. `ladder_rung_3/rref` — Reduced row echelon form

**Domain:** `rref` · **Source:** own generator (answer computed by code) · **Generator:** `r3_rref` (`number of rows m (columns m+2)=8`, seed `3000`)

```text
Consider the following 8×10 integer matrix A.

A =
[   1    1    1    1    1    2    0   -1    1   -3 ]
[  -1    0    0    0   -1    0    1    2    0    8 ]
[   0    1    2    0   -4    4    2    0    0    4 ]
[   1    2    3    0   -6    6    1    0    1    1 ]
[   1    0    1    0    0    2    2   -5    0   -9 ]
[   1    2    3    0   -6    6    0    2   -1    4 ]
[   1    0   -1    0    2   -2   -3   -1    1  -10 ]
[  -1   -2   -3    0    6   -6   -2    1   -2   -1 ]

Compute the reduced row echelon form R of A (leading entries equal to 1, zeros above and below every leading 1, zero rows at the bottom). Give all 80 entries of R row by row (first row left to right, then the second row, and so on, including zero rows) as one comma-separated list of exact numbers (integers or exact fractions a/b where needed).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, -2, 0, 0, 0, 0, 0, 0, 0, 1, 0, -1, 2, 0, 0, 0, -1, 0, 0, 0, 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0` (`list (rel_tol=0)`)

#### 9. `ladder_rung_3/linear_system` — Solving a system of linear equations

**Domain:** `linear_system` · **Source:** own generator (answer computed by code) · **Generator:** `r3_solve` (`matrix size n=10`, seed `3000`)

```text
Consider the following 10×10 integer matrix A and vector b.

A =
[  -1   -2    1   -2    0   -2   -2    1    2    2 ]
[   0   -1   -1   -1    0    0   -2    2    2    2 ]
[   0   -2   -1   -2    2   -1   -6    4    5    2 ]
[  -2   -4    1   -5   -2   -2   -1    2    2    6 ]
[  -2   -2    5   -2    0   -5   -3   -3    2   -3 ]
[  -1   -3   -1   -4    0    1    2    2   -1    8 ]
[   2    4    0    5    8    0   -2    1   -2   -7 ]
[   0   -2    0   -2    2   -3  -10    5    9   -1 ]
[   2    3   -4    4   -2    2   -3    4    3   -2 ]
[   2    2   -4    1    2    5    2    5   -1   -1 ]

b (as a column) =
[  5 ]
[  6 ]
[  8 ]
[ -9 ]
[ -9 ]
[ -3 ]
[ -7 ]
[  2 ]
[ -1 ]
[  2 ]

Solve the linear system A x = b (it has a unique solution). Give x_1, …, x_n as one comma-separated list of exact numbers (integers or exact fractions a/b where needed).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `3, -47, -21, 22, 9/2, -8, 13, -3, 6, -10` (`list (rel_tol=0)`)

#### 10. `ladder_rung_3/power_traces` — Traces of matrix powers

**Domain:** `power_traces` · **Source:** own generator (answer computed by code) · **Generator:** `r3_traces` (`matrix size n (powers 1..4)=8`, seed `3000`)

```text
Consider the following 8×8 integer matrix A.

A =
[  0  -2   2  -1   0  -1   2   2 ]
[  2   0   0   0   2   0   0   1 ]
[ -2   0  -1   1   1   0   0   0 ]
[  0   0  -2   0   0   0  -1   0 ]
[ -1  -1   0   2   0   0   1   0 ]
[  0   0   2   0   0  -2   0   2 ]
[  0   2  -1   0   0  -2   0   0 ]
[  1   0   0  -1   0   0   0   2 ]

Compute the traces of its powers: tr(A), tr(A²), tr(A³), tr(A⁴). Give these 4 numbers in this order as one comma-separated list of integers.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-1, -11, 59, 121` (`list (rel_tol=0)`)

</details>

### Rung 4 — Single template: 6x6 determinants (`bench/ladder/rung_4.jsonl`)

| # | ID | Domain | Title | Source | Check | Reference Answer |
|---:|---|---|---|---|---|---|
| 1 | `ladder_rung_4/determinant_01` | `determinant_01` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-292` |
| 2 | `ladder_rung_4/determinant_02` | `determinant_02` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-816` |
| 3 | `ladder_rung_4/determinant_03` | `determinant_03` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `8102` |
| 4 | `ladder_rung_4/determinant_04` | `determinant_04` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `21124` |
| 5 | `ladder_rung_4/determinant_05` | `determinant_05` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `4635` |
| 6 | `ladder_rung_4/determinant_06` | `determinant_06` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `2804` |
| 7 | `ladder_rung_4/determinant_07` | `determinant_07` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-7050` |
| 8 | `ladder_rung_4/determinant_08` | `determinant_08` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `636` |
| 9 | `ladder_rung_4/determinant_09` | `determinant_09` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `-3968` |
| 10 | `ladder_rung_4/determinant_10` | `determinant_10` | Determinant of an integer matrix | own generator (answer computed by code) | `num (rel_tol=0)` | `10537` |

<details>
<summary>Full problem statements (10 tasks)</summary>

#### 1. `ladder_rung_4/determinant_01` — Determinant of an integer matrix

**Domain:** `determinant_01` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4002`)

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[  4  -1   1   2  -2  -2 ]
[ -2  -2   2   0   1   4 ]
[  0   1   2  -1  -1  -3 ]
[ -4  -2   1  -4   3   3 ]
[  0   0  -1   4   4  -3 ]
[ -4  -1   1  -2   4   0 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-292` (`num (rel_tol=0)`)

#### 2. `ladder_rung_4/determinant_02` — Determinant of an integer matrix

**Domain:** `determinant_02` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4018`)

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[  4   0   3  -2  -4  -4 ]
[  0  -1  -2   2   3   4 ]
[  1  -4   4  -4  -2  -1 ]
[  3   1   2   1  -2   1 ]
[  3  -4  -1   1  -1  -1 ]
[ -3   0   2   2  -2   1 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-816` (`num (rel_tol=0)`)

#### 3. `ladder_rung_4/determinant_03` — Determinant of an integer matrix

**Domain:** `determinant_03` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4000`)

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[  2  -1  -1   2   2   2 ]
[ -3  -4   3   4   2   0 ]
[  0  -1   2   0  -3   1 ]
[  0   0   2  -3  -1  -1 ]
[ -1   4   4   3   2   0 ]
[ -4  -2   0   1   1   4 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `8102` (`num (rel_tol=0)`)

#### 4. `ladder_rung_4/determinant_04` — Determinant of an integer matrix

**Domain:** `determinant_04` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4013`)

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[  4   3   4   0  -4  -3 ]
[ -4   0  -4   3  -1  -4 ]
[ -3  -2   1   3  -2  -3 ]
[ -3  -3  -1   0   3  -2 ]
[ -4  -1   4   1   4   0 ]
[  3   0   1   4   3   1 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `21124` (`num (rel_tol=0)`)

#### 5. `ladder_rung_4/determinant_05` — Determinant of an integer matrix

**Domain:** `determinant_05` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4012`)

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[  2  -3   0   0   0   0 ]
[  1   3   3  -1   0   3 ]
[ -1  -4   4   2  -4  -2 ]
[  1  -3   2  -1   2   0 ]
[ -4  -3  -4  -1   0   1 ]
[  2  -3  -1   0   3   4 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `4635` (`num (rel_tol=0)`)

#### 6. `ladder_rung_4/determinant_06` — Determinant of an integer matrix

**Domain:** `determinant_06` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4004`)

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[  0   2   3  -4  -2   3 ]
[  2   0   2   2   4  -4 ]
[  0  -4  -2   3  -2  -1 ]
[  4   4  -3   1   0   3 ]
[  2  -2   4  -3   0   1 ]
[  1   3   1  -4   4   4 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `2804` (`num (rel_tol=0)`)

#### 7. `ladder_rung_4/determinant_07` — Determinant of an integer matrix

**Domain:** `determinant_07` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4009`)

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[  1   0  -4   1   4   3 ]
[  3   0   2   4  -3  -2 ]
[  2   2   0   4   2  -3 ]
[  2   3  -3  -1  -4   4 ]
[ -4  -4  -3   4  -1  -3 ]
[  2  -2   2   4  -2   0 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-7050` (`num (rel_tol=0)`)

#### 8. `ladder_rung_4/determinant_08` — Determinant of an integer matrix

**Domain:** `determinant_08` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4023`)

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[ -3   4  -1  -3  -4   2 ]
[ -1  -1   3   0   2   1 ]
[  4   3   3   0  -1  -1 ]
[  1   4   1   3  -1   2 ]
[  1   4   2   3   4   2 ]
[ -1   1   3   3   4   3 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `636` (`num (rel_tol=0)`)

#### 9. `ladder_rung_4/determinant_09` — Determinant of an integer matrix

**Domain:** `determinant_09` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4019`)

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[  0   4  -1   0   2   4 ]
[  1  -4   1   1  -1   3 ]
[ -2   1   3  -2   2  -2 ]
[ -2   4  -2  -4  -4   0 ]
[  0   2   0   0  -3   4 ]
[ -2   1   3   3  -3  -1 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-3968` (`num (rel_tol=0)`)

#### 10. `ladder_rung_4/determinant_10` — Determinant of an integer matrix

**Domain:** `determinant_10` · **Source:** own generator (answer computed by code) · **Generator:** `la_det_e4` (`matrix size n=6`, seed `4016`)

```text
Compute the determinant of the following 6×6 integer matrix A.

A =
[ -2   0   4   1   3  -1 ]
[ -3   4  -3   3   3   4 ]
[ -4   3   1  -2   3  -1 ]
[ -2   4  -1  -2  -3   1 ]
[  1   3  -3   1  -2  -3 ]
[ -4   4  -3   3  -1   0 ]

Give the exact value as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `10537` (`num (rel_tol=0)`)

</details>

## 4. Original Hackathon Sets (`set_3` and `set_4`)

Initial 10-task benchmarks (1–5k reasoning tokens on `DeepSeek-V4-Flash-0731`) used in the hackathon experiments and legacy-effect diagnosis.

### `set_3` — Ten distinct domains (`bench/set_3.jsonl`)

| # | ID | Domain | Title | Source | Check | Reference Answer |
|---:|---|---|---|---|---|---|
| 1 | `set_3/computer_science` | `computer_science` | Diffie–Hellman, p=227 | original (answer computed by code) | `exact` | `99` |
| 2 | `set_3/mathematics` | `mathematics` | Numbers using digits 1–8 divisible by 22 | AIME 2025 (problem 5) | `exact` | `279` |
| 3 | `set_3/finance` | `finance` | Project NPV | original (answer computed by code) | `num (rel_tol=0.001)` | `189.26` |
| 4 | `set_3/linguistics` | `linguistics` | Numerals of an invented language | original (answer computed by code) | `list` | `47, 83, 121` |
| 5 | `set_3/physics` | `physics` | Parachutist with quadratic drag | TheoremQA (question "A parachutist with mass m=80 kg…") | `num (rel_tol=0.01)` | `345.0` |
| 6 | `set_3/biology` | `biology` | GC content of 150 nucleotides | original (answer computed by code) | `exact` | `51` |
| 7 | `set_3/chemistry` | `chemistry` | NaHCO3 and MgCO3 mixture from mass loss | original (answer computed by code) | `num (rel_tol=0.001)` | `71.1` |
| 8 | `set_3/classics` | `classics` | Roman calendar dates | original (answer computed by code) | `list` | `27.02, 14.10, 02.05, 16.12, 08.07, 22.05` |
| 9 | `set_3/economics` | `economics` | Certainty equivalent of an offer with a bonus | TheoremQA (question "An investor has utility function…") | `num (rel_tol=0.001)` | `108610` |
| 10 | `set_3/music` | `music` | Just intonation: 13-note melody | original (answer computed by code) | `exact` | `31360/81` |

<details>
<summary>Full problem statements (10 tasks)</summary>

#### 1. `set_3/computer_science` — Diffie–Hellman, p=227

**Domain:** `computer_science` · **Source:** original (answer computed by code)

```text
Alice and Bob use the Diffie-Hellman key exchange with the public prime p=227 and generator g=2. Alice publishes A=69, Bob publishes B=197. Find the shared secret key.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `99` (`exact`)

#### 2. `set_3/mathematics` — Numbers using digits 1–8 divisible by 22

**Domain:** `mathematics` · **Source:** AIME 2025 (problem 5)

```text
There are $8!= 40320$ eight-digit positive integers that use each of the digits 1, 2, 3, 4, 5, 6, 7, 8 exactly once. Let N be the number of these integers that are divisible by $22$. Find the difference between $N$ and 2025.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `279` (`exact`)

#### 3. `set_3/finance` — Project NPV

**Domain:** `finance` · **Source:** original (answer computed by code)

```text
A project requires an initial investment of $1,000 today and returns $300, $400, $350, $250 and $200 at the end of years 1 through 5. The discount rate is 9% per year, compounded annually. Compute the net present value of the project. Give the value in dollars rounded to cents.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `189.26` (`num (rel_tol=0.001)`)

#### 4. `set_3/linguistics` — Numerals of an invented language

**Domain:** `linguistics` · **Source:** original (answer computed by code)

```text
Here are some numbers in an unknown language:
mo = 3
pa = 5
pa ne ri = 7
ripa = 10
ripa ne su = 14
tu = 25
tu ne pa ne ka = 31
ritu ne ri = 52
ritu ne mopa ne mo = 68
motu ne supa ne su = 99

Write in digits:
1. tu ne supa ne ri
2. motu ne pa ne mo
3. sutu ne supa ne ka

Give the three numbers in order, separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `47, 83, 121` (`list`)

#### 5. `set_3/physics` — Parachutist with quadratic drag

**Domain:** `physics` · **Source:** TheoremQA (question "A parachutist with mass m=80 kg…")

```text
A parachutist with mass m=80 kg is undergoing free fall. The drag force applied on him is $F_D = kv^2$, where v is the velocity measured relative to the air. The constant k=0.27 [Ns^2/m^2] is given. Find the distance traveled h in meters, until v=0.95$v_t$ is achieved, where $v_t$ is the terminal velocity. Return the numeric value.

Give the numerical value in meters.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `345.0` (`num (rel_tol=0.01)`)

#### 6. `set_3/biology` — GC content of 150 nucleotides

**Domain:** `biology` · **Source:** original (answer computed by code)

```text
What is the percent GC of the DNA sequence CGTAATGCCTTTCCCTAACAGAGTTTTTCGAACTCGTGTTGTCGAGCGACGGAATTAGATCAGTTAAATGGCAGAAAACTGGCAGGGCTTTTAGTCGTGGGATGATCAGTGGGTAAAGGTGGCGCGGGGTAACGCGCGCTAAGGCTCAGC? Round to the nearest integer. Answer with an integer only.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `51` (`exact`)

#### 7. `set_3/chemistry` — NaHCO3 and MgCO3 mixture from mass loss

**Domain:** `chemistry` · **Source:** original (answer computed by code)

```text
A 15.00 g mixture of sodium hydrogen carbonate (NaHCO3) and magnesium carbonate (MgCO3) is heated strongly until the mass no longer changes. On heating, 2 NaHCO3 → Na2CO3 + H2O + CO2 and MgCO3 → MgO + CO2; all water and carbon dioxide escape. The mass of the residue is 8.80 g. Use atomic masses H = 1.008, C = 12.011, O = 15.999, Na = 22.99, Mg = 24.305. What is the mass percentage of NaHCO3 in the original mixture? Give the value rounded to 1 decimal place.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `71.1` (`num (rel_tol=0.001)`)

#### 8. `set_3/classics` — Roman calendar dates

**Domain:** `classics` · **Source:** original (answer computed by code)

```text
Convert these Roman calendar dates (in a common, non-leap year; Roman counting is inclusive) to modern day.month form (DD.MM):
1. ante diem III Kalendas Martias
2. pridie Idus Octobres
3. ante diem VI Nonas Maias
4. ante diem XVII Kalendas Ianuarias
5. ante diem VIII Idus Iulias
6. ante diem XI Kalendas Iunias

Give the six dates in order, separated by commas.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `27.02, 14.10, 02.05, 16.12, 08.07, 22.05` (`list`)

#### 9. `set_3/economics` — Certainty equivalent of an offer with a bonus

**Domain:** `economics` · **Source:** TheoremQA (question "An investor has utility function…")

```text
An investor has utility function $U(x) = x^{1/4}$ for salary. He has a new job offer which pays $80,000 with a bonus. The bonus will be $0, $10000, $20000, $30000, $40000, $50000, or $60000, each with equal probability. What is the certainty equivalent value of this job offer?

Give the value in dollars rounded to the nearest 10.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `108610` (`num (rel_tol=0.001)`)

#### 10. `set_3/music` — Just intonation: 13-note melody

**Domain:** `music` · **Source:** original (answer computed by code)

```text
A melody is played starting on G4 tuned to 392 Hz. Every next note is tuned relative to the note immediately before it, using the just-intonation ratio of the interval between them: multiply by the ratio when the melody goes up, divide when it goes down, keep the frequency for a repeated note. Intervals are measured in semitones (C4 = middle C). Use exactly these ratios:
   0 semitones: 1/1
   1 semitones: 16/15
   2 semitones: 9/8
   3 semitones: 6/5
   4 semitones: 5/4
   5 semitones: 4/3
   6 semitones: 45/32
   7 semitones: 3/2
   8 semitones: 8/5
   9 semitones: 5/3
  10 semitones: 16/9
  11 semitones: 15/8
  12 semitones: 2/1

The melody:
G4 G4 D5 D5 E5 E5 D5 C5 C5 B4 B4 A4 G4

What is the frequency of the last note? Give it as a reduced fraction a/b in Hz (or an integer if b=1).

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `31360/81` (`exact`)

</details>

### `set_4` — Ten mathematics branches (`bench/set_4.jsonl`)

| # | ID | Domain | Title | Source | Check | Reference Answer |
|---:|---|---|---|---|---|---|
| 1 | `set_4/geometry` | `geometry` | Distance between the circumcenter and the orthocenter | original (answer computed by code) | `num (rel_tol=0.001)` | `2.2361` |
| 2 | `set_4/linear_algebra` | `linear_algebra` | Determinant of a 5×5 integer matrix | original (answer computed by code) | `exact` | `-970` |
| 3 | `set_4/calculus` | `calculus` | Improper integral ∫₀^∞ x²e⁻ˣ sin x dx | original (answer computed by code) | `num (rel_tol=0.001)` | `0.5000` |
| 4 | `set_4/differential_equations` | `differential_equations` | y″ + 2y′ + 5y = 10 cos x, find y(π) | original (answer computed by code) | `num (rel_tol=0.001)` | `-2.0864` |
| 5 | `set_4/series` | `series` | Double series | TheoremQA (question "Sum the series …") | `num (rel_tol=0.001)` | `0.28125` |
| 6 | `set_4/number_theory` | `number_theory` | Divisors of 9! ending in 1 | HMMT Feb 2025 (problem 1) | `exact` | `103` |
| 7 | `set_4/combinatorics` | `combinatorics` | Coloring the segments of a 2×2 grid | AIME 2025 (problem 18) | `exact` | `82` |
| 8 | `set_4/probability` | `probability` | Random subset of the divisors of 2025 | AIME 2025 (problem 22) | `exact` | `237` |
| 9 | `set_4/algebra` | `algebra` | Product of logarithms | AIME 2025 (problem 19) | `exact` | `106` |
| 10 | `set_4/complex_numbers` | `complex_numbers` | System with moduli of complex numbers | AIME 2025 (problem 8) | `exact` | `77` |

<details>
<summary>Full problem statements (10 tasks)</summary>

#### 1. `set_4/geometry` — Distance between the circumcenter and the orthocenter

**Domain:** `geometry` · **Source:** original (answer computed by code)

```text
Triangle ABC has vertices A = (0, 0), B = (10, 0), C = (3, 7). Let O be its circumcenter and H its orthocenter. Find the distance OH. Give only the distance, rounded to 4 decimal places.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `2.2361` (`num (rel_tol=0.001)`)

#### 2. `set_4/linear_algebra` — Determinant of a 5×5 integer matrix

**Domain:** `linear_algebra` · **Source:** original (answer computed by code)

```text
Compute the determinant of the 5×5 matrix
A = [[3, 4, 3, 3, 4], [5, -1, -2, 4, 3], [5, -2, -3, 3, 0], [-2, -3, 4, -4, 5], [2, 3, 5, -2, 5]]
(rows listed top to bottom). Answer with an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-970` (`exact`)

#### 3. `set_4/calculus` — Improper integral ∫₀^∞ x²e⁻ˣ sin x dx

**Domain:** `calculus` · **Source:** original (answer computed by code)

```text
Compute the improper integral ∫_0^∞ x^2 e^{-x} sin x dx. Give the exact value as a decimal.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `0.5000` (`num (rel_tol=0.001)`)

#### 4. `set_4/differential_equations` — y″ + 2y′ + 5y = 10 cos x, find y(π)

**Domain:** `differential_equations` · **Source:** original (answer computed by code)

```text
Solve the initial value problem y'' + 2y' + 5y = 10 cos x, y(0) = 0, y'(0) = 0, and compute y(π). Give the numerical value rounded to 4 decimal places.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `-2.0864` (`num (rel_tol=0.001)`)

#### 5. `set_4/series` — Double series

**Domain:** `series` · **Source:** TheoremQA (question "Sum the series …")

```text
Sum the series $\sum_{m=1}^{\infty} \sum_{n=1}^{\infty}\frac{m^2 n}{3^m(n3^m+m3^n)}$

Give the exact value as a decimal.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `0.28125` (`num (rel_tol=0.001)`)

#### 6. `set_4/number_theory` — Divisors of 9! ending in 1

**Domain:** `number_theory` · **Source:** HMMT Feb 2025 (problem 1)

```text
Compute the sum of the positive divisors (including $1$) of $9!$ that have units digit $1$.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `103` (`exact`)

#### 7. `set_4/combinatorics` — Coloring the segments of a 2×2 grid

**Domain:** `combinatorics` · **Source:** AIME 2025 (problem 18)

```text
Four unit squares form a $2\times 2$ grid. Each of the $12$ unit line segments forming the sides of the squares is colored either red or blue in such a way that each unit square has $2$ red sides and $2$ blue sides. One example is shown below (red is solid, blue is dashed). Find the number of such colorings.

\begin{tikzpicture}
    \foreach \x in {0,1} {
        \foreach \y in {0,1} {
            \draw[dashed, blue, very thick] (\x, \y) rectangle ++(1,1);
        }
    }
    
    \draw[red, very thick] (1,2) -- (2,2);
    \draw[red, very thick] (1,1) -- (1,2);
    \draw[red, very thick] (0,1) -- (1,1);
    \draw[red, very thick] (2,0) -- (2,1);
    \draw[red, very thick] (1,0) -- (2,0);
    \draw[red, very thick] (0,0) -- (1,0);
\end{tikzpicture}

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `82` (`exact`)

#### 8. `set_4/probability` — Random subset of the divisors of 2025

**Domain:** `probability` · **Source:** AIME 2025 (problem 22)

```text
Let $A$ be the set of positive integer divisors of $2025$. Let $B$ be a randomly selected subset of $A$. The probability that $B$ is a nonempty set with the property that the least common multiple of its elements is $2025$ is $\frac{m}{n}$, where $m$ and $n$ are relatively prime positive integers. Find $m + n$.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `237` (`exact`)

#### 9. `set_4/algebra` — Product of logarithms

**Domain:** `algebra` · **Source:** AIME 2025 (problem 19)

```text
The product
$$\prod_{k=4}^{63} \frac{\log_k \left(5^{k^2 - 1}\right)}{\log_{k+1} \left(5^{k^2 - 4}\right)} = \frac{\log_4 (5^{15})}{\log_5 (5^{12})} \cdot \frac{\log_5 (5^{24})}{\log_6 (5^{21})} \cdot \frac{\log_6 (5^{35})}{\log_7 (5^{32})} \dots \frac{\log_{63} (5^{3968})}{\log_{64} (5^{3965})}$$
is equal to $\frac{m}{n}$, where $m$ and $n$ are relatively prime positive integers. Find $m + n$.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `106` (`exact`)

#### 10. `set_4/complex_numbers` — System with moduli of complex numbers

**Domain:** `complex_numbers` · **Source:** AIME 2025 (problem 8)

```text
Let $k$ be a real number such that the system
\begin{align*} |25+20i-z|&=5\\ |z-4-k|&=|z-3i-k| \\ \end{align*}
has exactly one complex solution $z$. The sum of all possible values of $k$ can be written as $\frac{m}{n},$ where $m$ and $n$ are relatively prime positive integers. Find $m+n.$ Here $i=\sqrt{-1}.$

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

**Reference answer:** `77` (`exact`)

</details>
