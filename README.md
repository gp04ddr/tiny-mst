# tiny-mst

Fastest Python solver for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty.

`main.py` reads one graph from `/input/<id>.in` and writes the total weight of its minimum spanning tree (or `-1` when the graph is not connected) to `/output/<id>.out`. Kruskal's algorithm with a union-find (path halving + union by size); edges are visited in weight order via an index sort keyed on the weight list. Standard library only, no network.

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/gp04ddr/tiny-mst/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/gp04ddr/tiny-mst/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

## Run it

```sh
python3 main.py <input file> [output file]
```

## How it works

- Input: first line `n m`, then `m` lines of `u v w` (0-based endpoints, integer weights up to 2^62 − 1). Loops and parallel edges are allowed; equal weights are common.
- All integers are parsed at once with `map(int, data.split())`, then split into `u`/`v`/`w` lists by slicing.
- Edge order comes from `sorted(range(m), key=ws.__getitem__)` — a C-level key sort with no per-edge tuple built.
- Union-find with inlined path halving and union by size; the loop stops as soon as `n − 1` edges are taken, and `m < n − 1` short-circuits to `-1` before sorting.
- The answer is exact Python arbitrary-precision arithmetic (totals can exceed 2^63).

---

<sub>Entered on [make.fun](https://make.fun/?ref=642e47sz&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
