"""Random obstacle maze generator."""

import random


def generate(grid, density: float = 0.28):
    grid.clear_all()
    for r in range(grid.rows):
        for c in range(grid.cols):
            node = grid.nodes[r][c]
            if node in (grid.start, grid.goal):
                continue
            if random.random() < density:
                grid.set_wall(r, c)