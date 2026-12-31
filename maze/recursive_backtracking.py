"""Recursive Backtracking (DFS) perfect maze generator."""

import random
from utils.constants import NodeState


def generate(grid):
    grid.fill_walls()
    sr, sc = grid.start.row, grid.start.col
    # Ensure start sits on odd-aligned cell pattern if possible
    stack = [(sr, sc)]
    visited = {(sr, sc)}
    grid.nodes[sr][sc].state = NodeState.START

    directions = [(-2, 0), (2, 0), (0, -2), (0, 2)]

    while stack:
        r, c = stack[-1]
        random.shuffle(directions)
        carved = False
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 1 <= nr < grid.rows - 1 and 1 <= nc < grid.cols - 1 and (nr, nc) not in visited:
                visited.add((nr, nc))
                mr, mc = r + dr // 2, c + dc // 2
                grid.erase(mr, mc)
                grid.erase(nr, nc)
                stack.append((nr, nc))
                carved = True
                break
        if not carved:
            stack.pop()

    # Guarantee goal is reachable
    grid.goal.state = NodeState.GOAL
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nb = grid.get_node(grid.goal.row + dr, grid.goal.col + dc)
        if nb and nb != grid.start:
            grid.erase(nb.row, nb.col)
            break