#!/usr/bin/env python3
"""Fastest Python MST solver for make.fun's Minimum Spanning Tree Blitz.

Reads one graph and writes the total weight of its minimum spanning tree,
or -1 when the graph is disconnected.

Usage:
    python3 main.py                # read the single file in /input/,
                                   # write /output/<id>.out
    python3 main.py in.txt out.txt # explicit paths (local testing)

Input:  first line "n m", then m lines "u v w" (0-based vertices).
Output: one line, the MST total weight (full decimal, may exceed 2^63),
        or -1 if no spanning tree exists.

Algorithm: Kruskal. The whole input is parsed in bulk, edges are visited
in weight order via an index sort keyed on the weight column, and a
union-find (path compression, union by size encoded as negative root
values) tracks components. Standard library only, fully deterministic.
"""

import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    n, m = nums[0], nums[1]
    if n == 1:
        return 0
    rest = nums[2:]
    us = rest[0::3]
    vs = rest[1::3]
    ws = rest[2::3]

    # parent[x] >= 0: x's parent. parent[root] < 0: minus the tree size.
    parent = [-1] * n
    total = 0
    taken = 0
    need = n - 1

    for i in sorted(range(m), key=ws.__getitem__):
        a = us[i]
        b = vs[i]
        ra = a
        while parent[ra] >= 0:
            ra = parent[ra]
        while parent[a] >= 0:
            parent[a], a = ra, parent[a]
        rb = b
        while parent[rb] >= 0:
            rb = parent[rb]
        while parent[b] >= 0:
            parent[b], b = rb, parent[b]
        if ra == rb:
            continue
        if parent[ra] > parent[rb]:
            ra, rb = rb, ra
        parent[ra] += parent[rb]
        parent[rb] = ra
        total += ws[i]
        taken += 1
        if taken == need:
            return total
    return -1


def main(argv):
    if len(argv) >= 3:
        in_path, out_path = argv[1], argv[2]
    else:
        name = next(f for f in os.listdir("/input") if f.endswith(".in"))
        in_path = os.path.join("/input", name)
        out_path = os.path.join("/output", name[:-3] + ".out")
    with open(in_path, "rb") as fh:
        data = fh.read()
    answer = solve(data)
    with open(out_path, "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main(sys.argv)
