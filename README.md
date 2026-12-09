# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/hyrenk722/maze-blitz-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/hyrenk722/maze-blitz-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Exact shortest-path solver for batches of grid mazes, in Python 3.13,
standard library only, for the
[make.fun bounty](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

## How it works

`main.py` reads every batch file mounted under `/input` and writes one
answer per maze to `/output/<id>.out`: the length of the shortest
4-directional path from `S` to `E`, or `-1` when there is none. A batch
holds up to 64 mazes, each up to 120x120 cells.

- Each maze is loaded into a wall-padded bytearray grid, so neighbour
  lookups never need bounds checks.
- Breadth-first search with a deque; visited cells are marked by writing
  the wall byte into the grid itself — one lookup per neighbour.
- A wall-free maze takes a Manhattan-distance fast path.
- The line-based parser also tolerates space-separated cells.

Every answer is the exact shortest path — no greedy, no heuristic.

## Run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## License

MIT — see [LICENSE](LICENSE).
