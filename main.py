#!/usr/bin/env python3
"""Minimum spanning tree weight, as fast as pure Python allows.

Reads one graph ("n m" then m lines of "u v w", 0-based vertices) and
writes the total weight of its minimum spanning tree, or -1 when the
graph is disconnected.

With no arguments it takes the single file in /input/ and writes the
matching file in /output/. With two arguments they are the input and
output paths, for local testing.
"""

import os
import sys


def solve(data):
    """Return the MST total weight for the graph encoded in `data` bytes."""
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return 0
    # Stride slices pull the three columns apart at C speed.
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    del nums
    # Sort edge indices by weight: comparing plain int keys beats
    # comparing (w, u, v) tuples, and no tuples are built at all.
    order = sorted(range(len(ws)), key=ws.__getitem__)

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    for i in order:
        u = us[i]
        v = vs[i]
        # Find u's root, halving the path as we go.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += ws[i]
        taken += 1
        if taken == need:
            return total
    return -1


def main(argv):
    if len(argv) >= 3:
        in_path, out_path = argv[1], argv[2]
    else:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
        name = names[0]
        in_path = os.path.join("/input", name)
        out_path = os.path.join("/output", name[:-3] + ".out")
        os.makedirs("/output", exist_ok=True)
    with open(in_path, "rb") as fh:
        data = fh.read()
    answer = solve(data)
    with open(out_path, "w") as fh:
        fh.write(str(answer))
        fh.write("\n")


if __name__ == "__main__":
    main(sys.argv)
