# tiny-mst

Fastest Python solver for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty.

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/gp04ddr/tiny-mst/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/gp04ddr/tiny-mst/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

## What it does

Reads one undirected graph and writes the total weight of its minimum
spanning tree, or `-1` if the graph is disconnected.

Input: a first line `n m`, then `m` lines of `u v w` with 0-based
vertices. Self-loops and multi-edges are allowed; weights may be huge
(the answer can exceed 2^63 and is printed in full).

## How it works

Kruskal's algorithm, tuned for CPython:

- The whole input is parsed in bulk: `map(int, data.split())` converts
  every number at C speed, and stride slices separate the `u`, `v` and
  `w` columns without a Python-level loop.
- Edge indices are sorted by weight with the weight list itself as the
  key source, so the sort compares plain integers and never builds
  per-edge tuples. The sort is stable, keeping the order deterministic.
- Union-find with path halving and union by size is inlined into the
  scan loop, which stops as soon as the tree has `n - 1` edges.

Standard library only, no network, deterministic output.

## Usage

Bounty mode (reads the single file in `/input/`, writes `/output/`):

```
python3 main.py
```

Local testing with explicit paths:

```
python3 main.py graph.in graph.out
```
