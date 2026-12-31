from core.grid import Grid
from utils.constants import NodeState


def test_grid_start_goal():
    g = Grid(10, 10)
    assert g.start.state == NodeState.START
    assert g.goal.state == NodeState.GOAL

def test_wall_blocks_neighbors():
    g = Grid(5, 5)
    g.set_start(2, 2)
    g.set_goal(4, 4)
    g.set_wall(2, 3)
    nbs = [n.pos for n, _ in g.get_neighbors(g.start, allow_diagonal=False)]
    assert (2, 3) not in nbs