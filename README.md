# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/IqbalRebel21/musecloe-mst-20261212/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/IqbalRebel21/musecloe-mst-20261212/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree total weight for one undirected weighted
graph (up to 50,000 vertices, 100,000 edges, weights to 2^62 - 1),
or -1 when the graph is not connected.

`main.py` (Python 3.13, standard library only) reads the graph from
`/input/<id>.in` and writes the answer to `/output/<id>.out`.

Approach: Kruskal. Input is parsed with `map(int, data.split())`,
each edge is packed into a single int (`w << 32 | u << 16 | v`) so
sorting is a plain int sort, and union-find uses path halving with
union by size, stopping as soon as the tree is complete. Python's
big ints keep weights and the total (which can pass 2^63) exact.
