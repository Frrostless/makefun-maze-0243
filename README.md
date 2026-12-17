# Fastest Python 3.13 Maze Shortest-Path Solver

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Frrostless/makefun-maze-0243/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Frrostless/makefun-maze-0243/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

For every maze in the input file, writes the number of moves in a
shortest path from S to E, or -1 when E cannot be reached, one answer
per line in file order.

The solver is a bidirectional breadth-first search over a padded byte
grid: each maze is translated to bytes (0 wall, 1 open), wrapped in a
wall border so neighbour checks need no bounds tests, and searched
from both ends a level at a time, always widening the smaller
frontier. Exact per-cell distances make every meeting edge an exact
path length. A maze with no walls at all is answered by the Manhattan
distance directly.

Verified against the kit's three public examples and against a plain
breadth-first search on 3,000 random mazes (sizes 1x1 to 25x25, wall
shares 0 to 50%), with no mismatches.

## Run it

```sh
python3 main.py
```

Reads the sole file in `$MAKEFUN_INPUT_DIR` (default `/input`) and
writes the matching `.out` file to `$MAKEFUN_OUTPUT_DIR`
(default `/output`).
