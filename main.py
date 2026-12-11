"""Minimum Spanning Tree Blitz solver.

Reads the single graph in /input/<id>.in and writes the exact total
weight of its minimum spanning tree (or -1 when disconnected) to
/output/<id>.out.

Kruskal with each edge packed into one int (w << 32 | u << 16 | v) so
the sort is a plain int sort, plus union-find with path halving.
Weights run to 2^62 - 1 and the answer can pass 2^63; Python ints
keep both exact.
"""

import os


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return 0
    it = iter(nums)
    next(it)
    next(it)
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    ans = solve(data)
    out = "/output/" + name.rsplit(".", 1)[0] + ".out"
    with open(out, "w") as f:
        f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
