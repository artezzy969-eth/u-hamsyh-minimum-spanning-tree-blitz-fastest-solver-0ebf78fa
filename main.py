#!/usr/bin/env python3
"""Minimum spanning tree total weight (Kruskal, packed-int sort).

Reads the single case file from the input dir (env MAKEFUN_INPUT_DIR,
default /input), writes the answer to the output dir (env
MAKEFUN_OUTPUT_DIR, default /output) as <id>.out. Stdlib only, exact
Python ints throughout -- weights reach 2**62 - 1 and answers can pass
2**63, so floats are never used anywhere.
"""
import os
import sys


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            name = f
            break
    if name is None:
        return 1
    case_id = name[:-3]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        answer = "0"
    else:
        packed = []
        ap = packed.append
        # Pack each edge into one int so the sort is a single C-level
        # int sort ordered by weight first: (w << 32) | (u << 16) | v.
        # u, v < 50000 need 16 bits each; w < 2**62 needs 62 bits.
        # Self-loops can never be in a tree; drop them at pack time.
        # The range bound keeps every read triple complete even if the
        # file were cut short; well-formed input has exactly 3*m of them.
        for i in range(2, len(nums) - 2, 3):
            u = nums[i]
            v = nums[i + 1]
            if u != v:
                ap((nums[i + 2] << 32) | (u << 16) | v)
        packed.sort()
        need = n - 1
        total = 0
        taken = 0
        if len(packed) >= need:
            # Fewer usable edges than a tree needs means disconnected;
            # skip the loop entirely in that case.
            parent = list(range(n))
            size = [1] * n
            for e in packed:
                v = e & 0xFFFF
                u = (e >> 16) & 0xFFFF
                # Iterative find with path halving, inlined (no call overhead).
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
                    total += e >> 32
                    taken += 1
                    if taken == need:
                        break
        answer = str(total) if taken == need else "-1"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, case_id + ".out")
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w") as fh:
        fh.write(answer + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
