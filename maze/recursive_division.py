"""Recursive Division maze generator."""

import random
from utils.constants import NodeState


def generate(grid):
    grid.clear_all()
    # Border walls
    for r in range(grid.rows):
        grid.set_wall(r, 0)
        grid.set_wall(r, grid.cols - 1)
    for c in range(grid.cols):
        grid.set_wall(0, c)
        grid.set_wall(grid.rows - 1, c)

    def divide(r_min, r_max, c_min, c_max):
        height = r_max - r_min
        width = c_max - c_min
        if height < 3 or width < 3:
            return

        horizontal = height > width if height != width else random.choice([True, False])

        if horizontal:
            possible_rows = list(range(r_min + 2, r_max - 1, 2))
            if not possible_rows:
                return
            wall_r = random.choice(possible_rows)
            passage_c = random.randrange(c_min + 1, c_max)
            for c in range(c_min + 1, c_max):
                if c != passage_c:
                    grid.set_wall(wall_r, c)
            divide(r_min, wall_r, c_min, c_max)
            divide(wall_r, r_max, c_min, c_max)
        else:
            possible_cols = list(range(c_min + 2, c_max - 1, 2))
            if not possible_cols:
                return
            wall_c = random.choice(possible_cols)
            passage_r = random.randrange(r_min + 1, r_max)
            for r in range(r_min + 1, r_max):
                if r != passage_r:
                    grid.set_wall(r, wall_c)
            divide(r_min, r_max, c_min, wall_c)
            divide(r_min, r_max, wall_c, c_max)

    divide(0, grid.rows - 1, 0, grid.cols - 1)
    grid.start.state = NodeState.START
    grid.goal.state = NodeState.GOAL