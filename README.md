# tiny-mst

Fastest Python solver for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty.

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/gp04ddr/tiny-mst/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/gp04ddr/tiny-mst/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

## What it does

Reads one undirected weighted graph and writes the total weight of its
minimum spanning tree — or `-1` when the graph is disconnected.
A single vertex counts as connected with total weight `0`.
Self-loops and multi-edges are handled; weights and the answer may be
arbitrarily large integers (the answer can exceed 2^63) and are printed
in full.

## How it works

Kruskal's algorithm, tuned for raw speed in pure Python:

- The whole input is parsed in one bulk pass, then split into the
  `u` / `v` / `w` columns with stride slices — no per-line work.
- Edges are visited in weight order through an index sort keyed on the
  weight column, so the sort compares plain integers and builds no
  tuples.
- Union-find with path compression and union by size (encoded as
  negative root values, so no second array) is inlined into the scan
  loop, and the scan stops as soon as `n - 1` edges are taken.

Standard library only, no network, fully deterministic.

## Usage

```sh
python3 main.py                # read the single file in /input/,
                               # write /output/<id>.out
python3 main.py in.txt out.txt # explicit paths, for local testing
```

Input format: first line `n m`, then `m` lines `u v w` with 0-based
vertex numbers. Output: one line with the MST total weight, or `-1`.

## License

MIT — see [LICENSE](LICENSE).
