# Shortest paths in a weighted directed graph

- id: `ladder_rung_1/algorithms`
- source: own generator in the style of CLRS-Text (dijkstra / floyd_warshall tasks); license: CC BY-NC-SA 4.0 (this repository)
- generator: `r1d_shortest_paths`, number of vertices N = 44, seed 1000
- selection: median 15577 tok., CV 0.16, correct 4/5

## Statement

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

## Reference answer

`0,21,13,12,25,31,15,28,17,18,22,13,1,11,25,14,25,28,25,7,27,4,20,27,33,14,28,11,17,25,8,23,16,29,27,29,36,25,22,26,31,5,25,26` — check: comma-separated list, exact match
