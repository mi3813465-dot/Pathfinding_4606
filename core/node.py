"""Node representation for the pathfinding grid."""

from utils.constants import NodeState


class Node:
    __slots__ = (
        "row", "col", "state", "weight", "g", "h", "f",
        "parent", "anim_progress"
    )

    def __init__(self, row: int, col: int):
        self.row = row
        self.col = col
        self.state = NodeState.EMPTY
        self.weight = 1.0
        self.g = float("inf")
        self.h = 0.0
        self.f = float("inf")
        self.parent = None
        self.anim_progress = 1.0  # 0.0 -> 1.0 pop-in animation

    @property
    def pos(self):
        return (self.row, self.col)

    def is_walkable(self) -> bool:
        return self.state != NodeState.WALL

    def reset_search_data(self):
        self.g = float("inf")
        self.h = 0.0
        self.f = float("inf")
        self.parent = None
        if self.state in (NodeState.OPEN, NodeState.CLOSED, NodeState.PATH):
            self.state = NodeState.WEIGHT if self.weight > 1.0 else NodeState.EMPTY
            self.anim_progress = 1.0

    def reset_all(self):
        self.state = NodeState.EMPTY
        self.weight = 1.0
        self.g = float("inf")
        self.h = 0.0
        self.f = float("inf")
        self.parent = None
        self.anim_progress = 1.0

    def trigger_anim(self):
        self.anim_progress = 0.0

    def __lt__(self, other):
        return self.f < other.f