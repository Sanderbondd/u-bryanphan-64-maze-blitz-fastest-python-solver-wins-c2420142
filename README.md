# 64-Maze Blitz: Fastest Python Solver

[![bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Sanderbondd/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Sanderbondd/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast, exact shortest-path solver for batches of 2D grid mazes, written for
the [make.fun "64-Maze Blitz: Fastest Python Solver Wins" bounty](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
($2 prize, top 3 least CPU time share the prize).

## What it does

`main.py` (Python 3, standard library only) reads a batch of mazes and writes
one line per maze: the minimum number of 4-directional steps from `S` to `E`,
or `-1` if `E` cannot be reached. Input line 1 is `T` (1..64); each maze
starts with `R C` (2..120 each) followed by `R` lines of `.`, `#`, `S`, `E`.

## How it runs

Per the competition rules it reads the batch from `/input/<id>.in` (the only
file in `/input`) and writes the answers to `/output/<id>.out`. When no such
file exists (local testing) it falls back to reading standard input and
writing to standard output in the same format:

```sh
python3 main.py < sample.txt
```

## Algorithm

Bidirectional breadth-first search, one layer at a time, over a flat grid
padded with a ring of walls, so neighbours never need a bounds check. Each
round expands the smaller of the two frontiers (one growing from `S`, one
from `E`); when they meet, the sum of the two distances is the shortest
path. The search stops as soon as no shorter meeting is possible, and as
soon as either side's frontier runs out the goal is known to be
unreachable — so mazes where one end sits in a small pocket cost almost
nothing, and open grids cost about half a one-way search.

## Verification

- All three public examples reproduce the reference outputs byte-for-byte
  (`ex1-brief`, `ex2-edges`, `p1-practice`).
- Checked against an independent brute-force BFS on 300 random mazes, 12
  hand-built edge cases (adjacent `S`/`E`, diagonal-only, boxed-in `S`,
  2x120 and 120x2 corridors), 12 large mazes up to 120x120, 2,000 further
  random/serpentine/corridor mazes, and a 120x120 open grid (answer 238).
- Timing (local machine): practice test ~0.05 s; a beyond-spec stress test
  of 64 open 120x120 mazes (921,600 cells, ~3.7x the 250,000-cell cap)
  ~0.42 s — both far inside the 0.75 s per-case cap.

## License

MIT — see [LICENSE](LICENSE).
