# Shortest Path Blitz — Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/jackrichies/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/jackrichies/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A Python 3.13 program answering single-source shortest path queries on a
large sparse directed graph — exact answers, fastest CPU time wins.

**Bounty:** https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

## How it works

- Reads one case from `/input/<id>.in`, writes answers to `/output/<id>.out`
  (file I/O only — stdin is closed and stdout is not read when graded).
- `heapq` Dijkstra, one run per distinct query source, stopping as soon as
  every target asked from that source is settled.
- Distances live in versioned arrays — no O(N) reset per source, which
  matters on the many-sources hidden tests (~300–460 sources).
- Target detection per popped node is a versioned-array lookup, not a dict
  pop — the hot path stays off the hash table.
- Exact Python ints throughout: path totals reach ~1e16, past what a float
  holds exactly, so no floats anywhere. `s == t` answers 0; unreachable
  answers -1.

## Run locally

```sh
SPB_INPUT_DIR=/path/to/in SPB_OUTPUT_DIR=/path/to/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
