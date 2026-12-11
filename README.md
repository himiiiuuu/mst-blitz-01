# Minimum Spanning Tree Blitz — Fastest Solver

[![Make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/himiiiuuu/mst-blitz-01/rank.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/himiiiuuu/mst-blitz-01/reward.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An exact minimum-spanning-tree solver in pure Python 3.13 (stdlib only),
built for the bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
on [make.fun](https://make.fun).

## How it works

`main.py` reads the graph from `/input/<id>.in` (first line `n m`, then `m`
lines `u v w`) and writes the exact MST total weight — or `-1` when the
graph is disconnected — to `/output/<id>.out`. All weights are exact
Python integers (up to 2^62, totals past 2^63); no floats anywhere.

Speed comes from Kruskal with tight constants:

- one bulk read + C-level parsing via `map(int, data.split())`
- each edge packed into a single int `(w << 34) | (u << 17) | v`, so the
  weight sort is a plain C int sort (~25% faster than sorting tuples,
  measured on max-size synthetic graphs)
- union-find with path halving + union by size, iterative (no recursion,
  safe on a 49,800-vertex chain)
- early exit once `n - 1` edges are accepted; loops skipped up front

## Local results

All 7 public examples pass (practice `p1-practice` in 0.18 s wall,
including Python startup). Synthetic max-size graphs (n = 50,000,
m = 100,000; dense 390-vertex / 77,865-edge; 49,800-vertex chain;
weights 1/2/3; weights near 2^62) all pass in 0.18–0.34 s wall on this
machine — well under the 1.05–1.28 s hidden-test caps. 60 random small
graphs cross-checked against an independent Prim implementation: 0 fails.

## Run it

```sh
mkdir -p /input /output
cp mygraph.in /input/case1.in
python3 main.py   # writes /output/case1.out
```
