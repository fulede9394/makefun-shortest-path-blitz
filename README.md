# Shortest Path Blitz — fastest solver entry

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/fulede9394/makefun-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/fulede9394/makefun-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A Python 3.13 (stdlib only) entry for the make.fun "Shortest Path
Blitz: Fastest Solver Wins" bounty. It reads the single case file in
`/input` (`<id>.in`) and writes one answer per query to
`/output/<id>.out`: the exact least total weight of a directed path
from `s` to `t`, or `-1` when `t` is unreachable. Standard input and
output are not used.

## Algorithm

- The whole input is parsed in one `map(int, data.split())` pass.
- Queries are grouped by source. Each distinct source gets a single
  `heapq` Dijkstra run that stops as soon as every target asked from
  that source has been settled, so repeated query pairs and the
  common few-sources-many-queries shape cost one search per source,
  not per query.
- One distance array is shared across sources; nodes a run touches
  are recorded and reset afterwards, avoiding an O(N) allocation for
  each of potentially hundreds of sources.
- All arithmetic is exact integer arithmetic (weights up to 10^12,
  answers beyond 2^53); no floats are involved. Zero-weight edges and
  cycles, self-loops, and parallel edges are handled naturally by
  Dijkstra over non-negative weights; `s == t` answers 0.

## Files

- `main.py` — the entry program.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the owner's Solana wallet.
