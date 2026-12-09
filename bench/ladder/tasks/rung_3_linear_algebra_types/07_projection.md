# Orthogonal projection onto a subspace

- id: `ladder_rung_3/projection`
- source: own generator (answer computed by code); license: CC BY-NC-SA 4.0 (this repository)
- generator: `r3_projection`, number of spanning vectors k (in R^(k+2)) = 6, seed 3000
- selection: median 16692 tok., CV 0.11, correct 5/5

## Statement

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

## Reference answer

`-14/15, -46/15, 71/15, 34/15, -2, 11/5, -1/15, -4/15` — check: comma-separated list, exact match
