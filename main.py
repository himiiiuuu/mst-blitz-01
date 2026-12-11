#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz — fast exact Kruskal solver.

Reads the single graph file from /input/<id>.in and writes the exact MST
total weight (or -1 when disconnected) to /output/<id>.out.

Speed notes (all integer, stdlib only):
- one bulk read + C-level int parsing via map(int, data.split())
- edges packed into single ints (weight << 34) | (u << 17) | v so the
  weight sort is a plain C int sort (~25% faster than tuple sort)
- union-find with path halving + union by size, all locals bound
- early exit once n-1 edges are accepted; loops skipped before find
"""

import os

# The grader mounts the case at /input and collects /output; under the
# local process driver the same directories arrive via these env vars
# (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR), so read them with the
# container paths as fallback. Either way it is the same directory.
INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    names = os.listdir(INPUT_DIR)
    in_name = names[0]
    in_path = os.path.join(INPUT_DIR, in_name)
    case_id = in_name[:-3] if in_name.endswith(".in") else in_name

    with open(in_path, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        answer = 0
    else:
        # Pack each edge into one int: (weight << 34) | (u << 17) | v.
        # Vertices are < 2**17 (n <= 50000) and weights < 2**62, so the
        # packed int orders exactly by weight, then u, then v — and a
        # plain int sort in C beats sorting tuples by ~25%.
        edges = []
        append = edges.append
        idx = 2
        for _ in range(m):
            u = nums[idx]
            v = nums[idx + 1]
            w = nums[idx + 2]
            idx += 3
            if u != v:
                append((w << 34) | (u << 17) | v)

        edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1

        for e in edges:
            w = e >> 34
            u = (e >> 17) & 131071
            v = e & 131071
            # find(u) with path halving
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            ru = u
            # find(v) with path halving
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if ru != v:
                # union by size
                if size[ru] < size[v]:
                    ru, v = v, ru
                parent[v] = ru
                size[ru] += size[v]
                total += w
                taken += 1
                if taken == need:
                    break

        answer = total if taken == need else -1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, case_id + ".out"), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
