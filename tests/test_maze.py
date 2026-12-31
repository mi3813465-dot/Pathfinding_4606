from core.grid import Grid
from maze import random_maze


def test_random_maze_preserves_start_goal():
    g = Grid(12, 12)
    random_maze.generate(g, density=0.4)
    assert g.start.is_walkable()
    assert g.goal.is_walkable()