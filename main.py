"""Minimum spanning tree solver for make.fun's MST Blitz bounty.

Reads one graph and writes the total weight of its minimum spanning tree,
or -1 when the graph is not connected. Kruskal's algorithm with a
union-find (path halving + union by size); edges are visited in weight
order via an index sort keyed on the weight list.

Grader run: reads /input/<id>.in, writes /output/<id>.out (stdin is closed
and stdout is not read, so the answer must go to the file).
Local run: python3 main.py <input file> [output file]; with no arguments it
falls back to stdin/stdout.
"""

import os
import sys


def solve(data):
    """Total MST weight of the graph in data (bytes), or -1 if disconnected."""
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    # Edges sorted by weight: sort indices by the weight list with the
    # C-level __getitem__ key (faster than building/sorting (w, u, v)
    # tuples); u/v/weight are then read off the sliced lists.
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    order = sorted(range(m), key=ws.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        u = us[i]
        v = vs[i]
        # Find with path halving, inlined to avoid call overhead.
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += ws[i]
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    argv = sys.argv
    if len(argv) > 1:
        # Local run: python3 main.py <input file> [output file]
        with open(argv[1], 'rb') as f:
            data = f.read()
        text = str(solve(data)) + '\n'
        if len(argv) > 2:
            with open(argv[2], 'w') as f:
                f.write(text)
        else:
            sys.stdout.write(text)
        return
    in_dir = '/input'
    out_dir = '/output'
    names = sorted(os.listdir(in_dir)) if os.path.isdir(in_dir) else []
    inputs = [name for name in names if name.endswith('.in')]
    if inputs:
        # Grader run: /input holds one <id>.in per case; answer each to
        # /output/<id>.out.
        os.makedirs(out_dir, exist_ok=True)
        for name in inputs:
            with open(os.path.join(in_dir, name), 'rb') as f:
                data = f.read()
            with open(os.path.join(out_dir, name[:-3] + '.out'), 'w') as f:
                f.write(str(solve(data)) + '\n')
        return
    # Fallback: one graph on stdin, answer on stdout.
    sys.stdout.write(str(solve(sys.stdin.buffer.read())) + '\n')


if __name__ == '__main__':
    main()
