#!/usr/bin/env python3
"""Fast exact shortest-path solver for batches of 2D grid mazes.

Entry for the make.fun "64-Maze Blitz: Fastest Python Solver Wins" bounty.

For every maze in the batch, prints the minimum number of 4-directional
steps from 'S' to 'E', or -1 when 'E' cannot be reached.

Input / output (per the competition rules): the batch is read from
``/input/<id>.in`` -- the only file in ``/input`` -- and the answers are
written to ``/output/<id>.out``.  When no such file exists (local testing)
the program falls back to reading standard input and writing to standard
output, in exactly the same format: a first line holding T, then for each
maze a line "R C" followed by R lines of C characters ('.', '#', 'S', 'E').

Algorithm: bidirectional breadth-first search, one layer at a time, over
a flat grid padded with a ring of walls.  The wall ring means neighbours
never need a bounds check -- stepping off the edge just lands on a wall
cell.  Each round expands the smaller of the two frontiers (one growing
from 'S', one from 'E'); when the frontiers meet, the sum of the two
distances is the shortest path.  The search stops as soon as no shorter
meeting is possible, and as soon as either side's frontier runs out the
goal is known to be unreachable, so mazes where one end sits in a small
pocket cost almost nothing.
"""

import os
import sys

# A '#' byte becomes 1 (wall / already visited), every other byte 0 (open).
_TO_WALL = bytes(1 if i == 35 else 0 for i in range(256))


def shortest_path(grid, start, goal, width):
    """Fewest 4-directional steps from start to goal, or -1.

    Bidirectional layer-by-layer BFS over the flat wall-padded grid.
    Two distance lists hold the distance from the start side and from
    the goal side.  Each round expands the smaller frontier.  When a
    search reaches a cell the other side has already visited, the sum of
    the two distances is a candidate answer; the search stops once no
    shorter meeting is still possible (both frontiers one layer further
    out would already reach or pass the best candidate found).  If either
    side's frontier runs out, its whole component is explored and the
    goal is unreachable.  This explores far fewer cells than a one-way
    search on open grids and on mazes where one end sits in a small
    pocket, and no more on corridors.
    """
    n = len(grid)
    ds = [-1] * n
    de = [-1] * n
    ds[start] = 0
    de[goal] = 0
    fs = [start]
    fe = [goal]
    d_s = 0
    d_e = 0
    best = -1
    while fs and fe:
        if len(fs) <= len(fe):
            d_s += 1
            nxt = []
            append = nxt.append
            for cell in fs:
                for nb in (cell - 1, cell + 1, cell - width, cell + width):
                    if not grid[nb] and ds[nb] < 0:
                        if de[nb] >= 0:
                            cand = d_s + de[nb]
                            if best < 0 or cand < best:
                                best = cand
                        else:
                            ds[nb] = d_s
                            append(nb)
            fs = nxt
        else:
            d_e += 1
            nxt = []
            append = nxt.append
            for cell in fe:
                for nb in (cell - 1, cell + 1, cell - width, cell + width):
                    if not grid[nb] and de[nb] < 0:
                        if ds[nb] >= 0:
                            cand = d_e + ds[nb]
                            if best < 0 or cand < best:
                                best = cand
                        else:
                            de[nb] = d_e
                            append(nb)
            fe = nxt
        if best >= 0 and d_s + d_e + 1 >= best:
            break
    return best


def solve_batch(data):
    """Solve every maze in one input batch; return the answer lines."""
    tokens = data.split()
    pos = 0
    total = int(tokens[pos])
    pos += 1
    answers = []
    append_answer = answers.append

    for _ in range(total):
        rows = int(tokens[pos])
        cols = int(tokens[pos + 1])
        pos += 2
        width = cols + 2
        # Flat grid with a one-cell wall border; walls are marked visited.
        grid = bytearray(b"\x01") * ((rows + 2) * width)
        start = -1
        goal = -1
        for r in range(rows):
            line = tokens[pos]
            pos += 1
            base = (r + 1) * width + 1
            grid[base:base + cols] = line.translate(_TO_WALL)
            i = line.find(b"S")
            if i >= 0:
                start = base + i
            i = line.find(b"E")
            if i >= 0:
                goal = base + i

        append_answer(shortest_path(grid, start, goal, width))

    return answers


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = []
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    if len(names) == 1:
        in_path = os.path.join(in_dir, names[0])
        with open(in_path, "rb") as f:
            data = f.read()
        answers = solve_batch(data)
        stem = os.path.splitext(names[0])[0]
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError:
            pass
        out_path = os.path.join(out_dir, stem + ".out")
        with open(out_path, "wb") as f:
            f.write("\n".join(map(str, answers)).encode())
            f.write(b"\n")
    else:
        data = sys.stdin.buffer.read()
        answers = solve_batch(data)
        sys.stdout.write("\n".join(map(str, answers)))
        if answers:
            sys.stdout.write("\n")


if __name__ == "__main__":
    main()
