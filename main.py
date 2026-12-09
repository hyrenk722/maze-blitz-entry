"""Exact shortest-path solver for 64 grid mazes (make.fun: 64-Maze Blitz).

Reads a batch of up to 64 mazes and writes one shortest 4-directional
step count S -> E per maze, or -1 if unreachable.

I/O: like the sibling Knapsack Blitz entry, if /input holds a batch file
it is read and /output/<id>.out is written; otherwise the batch is read
from stdin and answers are written to stdout (the brief's sample runs
`python3 main.py < sample.txt`).

Method per maze (all exact, stdlib only):
  * wall-free maze -> Manhattan distance (no search needed);
  * otherwise BFS on a wall-padded flat grid. Visited cells are marked
    by writing '#' into the grid itself, so each neighbour test is a
    single bytearray lookup and no bounds check or divmod is needed.
    The goal is tested at generation time, so the search stops the
    moment the goal's level is generated.
"""
import os
import sys
from collections import deque


def _bfs(grid, W, start, goal):
    if start == goal:
        return 0
    grid[start] = 35  # '#'
    q = deque([start])
    append = q.append
    popleft = q.popleft
    dist = 0
    while q:
        dist += 1
        for _ in range(len(q)):
            p = popleft()
            n = p - W
            if grid[n] != 35:
                if n == goal:
                    return dist
                grid[n] = 35
                append(n)
            n = p + W
            if grid[n] != 35:
                if n == goal:
                    return dist
                grid[n] = 35
                append(n)
            n = p - 1
            if grid[n] != 35:
                if n == goal:
                    return dist
                grid[n] = 35
                append(n)
            n = p + 1
            if grid[n] != 35:
                if n == goal:
                    return dist
                grid[n] = 35
                append(n)
    return -1


def solve(data: bytes) -> str:
    # Line-based parse: tolerant of space-separated cells and trailing
    # whitespace (rows are rejoined whitespace-free); the spec format
    # (contiguous C-char rows) is the fast path of the same code.
    lines = [ln for ln in data.splitlines() if ln.strip()]
    t = int(lines[0])
    pos = 1
    out = []
    for _ in range(t):
        R, C = map(int, lines[pos].split())
        pos += 1
        rows = []
        for _ in range(R):
            rows.append(b''.join(lines[pos].split()))
            pos += 1
        W = C + 2
        grid = bytearray(b'#' * (W * (R + 2)))
        s = e = -1
        has_wall = False
        for r in range(R):
            row = rows[r][:C].ljust(C, b'#')  # F1: wrong-length row must not resize grid
            grid[(r + 1) * W + 1:(r + 1) * W + 1 + C] = row
            if not has_wall and 35 in row:
                has_wall = True
            i = row.find(b'S')
            if i >= 0:
                s = (r + 1) * W + i + 1
            j = row.find(b'E')
            if j >= 0:
                e = (r + 1) * W + j + 1
        if s < 0 or e < 0:
            out.append('-1')
            continue
        if not has_wall:
            sr, sc = divmod(s, W)
            er, ec = divmod(e, W)
            out.append(str(abs(sr - er) + abs(sc - ec)))
            continue
        out.append(str(_bfs(grid, W, s, e)))
    return '\n'.join(out) + '\n'


def main():
    names = []
    try:
        names = os.listdir('/input')
    except OSError:
        names = []
    names = [n for n in names if n.endswith('.in')]
    if names:
        # Process every batch file present (the harness mounts one per
        # run; looping costs nothing and covers a multi-file mount).
        os.makedirs('/output', exist_ok=True)  # F3: never die because /output is missing
        for in_name in sorted(names):
            with open('/input/' + in_name, 'rb') as f:
                data = f.read()
            out_id = in_name[:-3]
            with open('/output/' + out_id + '.out', 'w') as f:
                f.write(solve(data))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == '__main__':
    main()
