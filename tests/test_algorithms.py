from core.grid import Grid
from core.pathfinder import create_search_generator
from utils.constants import AlgorithmType


def test_all_algorithms_find_path():
    for algo in AlgorithmType:
        g = Grid(10, 10)
        g.set_start(0, 0)
        g.set_goal(5, 5)
        done = None
        for step in create_search_generator(g, algo, "Manhattan"):
            if step["type"] == "done":
                done = step
                break
        assert done is not None and done["found"] is True