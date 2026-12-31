"""Randomized Prim's Algorithm maze generator."""

import random
from utils.constants import NodeState


def generate(grid):
    grid.fill_walls()
    sr, sc = grid.start.row, grid.start.col
    visited = {(sr, sc)}
    walls = []

    def add_frontier(r, c):
        for dr, dc in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
            nr, nc = r + dr, c + dc
            if 1 <= nr < grid.rows - 1 and 1 <= nc < grid.cols - 1 and (nr, nc) not in visited:
                walls.append((nr, nc, r + dr // 2, c + dc // 2))

    add_frontier(sr, sc)

    while walls:
        idx = random.randrange(len(walls))
        nr, nc, mr, mc = walls.pop(idx)
        if (nr, nc) not in visited:
            visited.add((nr, nc))
            grid.erase(mr, mc)
            grid.erase(nr, nc)
            add_frontier(nr, nc)

    grid.start.state = NodeState.START
    grid.goal.state = NodeState.GOAL
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nb = grid.get_node(grid.goal.row + dr, grid.goal.col + dc)
        if nb and nb != grid.start:
            grid.erase(nb.row, nb.col)
            break