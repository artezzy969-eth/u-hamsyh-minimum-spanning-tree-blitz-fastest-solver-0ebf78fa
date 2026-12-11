# Minimum Spanning Tree Blitz: Fastest Solver Wins

Entry for the make.fun bounty
`u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`.

## Task

Read one undirected weighted graph from `/input/<id>.in` and write the
total weight of its minimum spanning tree to `/output/<id>.out`, or `-1`
if the graph is disconnected. `n` is 1..50,000, `m` is 0..100,000,
weights are exact integers in `0 .. 2**62 - 1`, and the answer can pass
2**63, so exact Python ints are used throughout — never floats.

## Solver (`main.py`, Python 3.13 stdlib only)

Kruskal's algorithm, tuned for speed:

- Parse the whole file at once with `data.split()` + `map(int, ...)`.
- Pack each edge into a single int `(w << 32) | (u << 16) | v` so the
  sort is one C-level integer sort ordered by weight first. Self-loops
  are dropped at pack time (they can never be in a tree).
- Union-find with iterative path halving and union by size on plain
  lists, with the find loop inlined in the main pass (no per-edge
  function calls). Stops as soon as `n - 1` edges are accepted.
- `n == 1` answers `0` immediately; fewer than `n - 1` accepted edges
  means the graph is disconnected and the answer is `-1`.
- Writes the answer atomically (`<id>.out.tmp` + `os.replace`) with
  mode `0644`.

## License

MIT — see `LICENSE`.
