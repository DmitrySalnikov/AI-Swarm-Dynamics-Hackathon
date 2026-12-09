# Number of states in a cubic box

- id: `ladder_rung_2/quantum_mechanics`
- source: own generator (answer computed by code); license: CC BY-NC-SA 4.0 (this repository)
- generator: `r2_box_states`, energy bound E_max in units of E1 (actual value p minus 0..9) = 430, seed 2000
- selection: median 18316 tok., CV 0.20, correct 8/8

## Statement

```text
A particle is confined in a cubic box with impenetrable walls. Its energy levels are E = (n_x² + n_y² + n_z²)·E1, where n_x, n_y, n_z = 1, 2, 3, … are positive integers and E1 = h²/(8mL²). Every ordered triple (n_x, n_y, n_z) is a distinct quantum state (ignore spin); for example, (1, 1, 2), (1, 2, 1) and (2, 1, 1) are three different states.

How many quantum states have energy E ≤ 429·E1? Give the count as an integer.

Think it through, then finish with a final line of the form `ANSWER: <your answer>`.
```

## Reference answer

`4181` — check: number, exact match
