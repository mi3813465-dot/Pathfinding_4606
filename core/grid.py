"""Grid model managing nodes, start/goal positions, and neighbors."""

import math
from core.node import Node
from utils.constants import NodeState, DIRS_4, DIRS_8, WEIGHT_COST
from utils.validators import is_in_bounds


class Grid:
    def __init__(self, rows: int, cols: int):
        self.rows = rows
        self.cols = cols
        self.nodes = [[Node(r, c) for c in range(cols)] for r in range(rows)]
        self.start = self.nodes[rows // 2][cols // 5]
        self.goal = self.nodes[rows // 2][cols - cols // 5 - 1]
        self.start.state = NodeState.START
        self.goal.state = NodeState.GOAL

    def get_node(self, row: int, col: int) -> Node | None:
        if is_in_bounds(row, col, self.rows, self.cols):
            return self.nodes[row][col]
        return None

    def set_start(self, row: int, col: int):
        node = self.get_node(row, col)
        if not node or node == self.goal:
            return
        self.start.state = NodeState.EMPTY
        self.start = node
        self.start.weight = 1.0
        self.start.state = NodeState.START
        self.start.trigger_anim()

    def set_goal(self, row: int, col: int):
        node = self.get_node(row, col)
        if not node or node == self.start:
            return
        self.goal.state = NodeState.EMPTY
        self.goal = node
        self.goal.weight = 1.0
        self.goal.state = NodeState.GOAL
        self.goal.trigger_anim()

    def set_wall(self, row: int, col: int):
        node = self.get_node(row, col)
        if not node or node in (self.start, self.goal):
            return
        node.state = NodeState.WALL
        node.weight = 1.0
        node.trigger_anim()

    def set_weight(self, row: int, col: int):
        node = self.get_node(row, col)
        if not node or node in (self.start, self.goal):
            return
        node.state = NodeState.WEIGHT
        node.weight = WEIGHT_COST
        node.trigger_anim()

    def erase(self, row: int, col: int):
        node = self.get_node(row, col)
        if not node or node in (self.start, self.goal):
            return
        node.state = NodeState.EMPTY
        node.weight = 1.0

    def get_neighbors(self, node: Node, allow_diagonal: bool = False):
        dirs = DIRS_8 if allow_diagonal else DIRS_4
        neighbors = []
        for dr, dc in dirs:
            nr, nc = node.row + dr, node.col + dc
            if is_in_bounds(nr, nc, self.rows, self.cols):
                nb = self.nodes[nr][nc]
                if not nb.is_walkable():
                    continue
                # Prevent corner cutting on diagonal move
                if allow_diagonal and dr != 0 and dc != 0:
                    if not (
                        self.nodes[node.row + dr][node.col].is_walkable()
                        and self.nodes[node.row][node.col + dc].is_walkable()
                    ):
                        continue
                step_dist = math.sqrt(2) if (dr != 0 and dc != 0) else 1.0
                move_cost = step_dist * nb.weight
                neighbors.append((nb, move_cost))
        return neighbors

    def clear_search(self):
        for row in self.nodes:
            for node in row:
                if node not in (self.start, self.goal):
                    node.reset_search_data()
                else:
                    node.g = float("inf")
                    node.h = 0.0
                    node.f = float("inf")
                    node.parent = None
        self.start.state = NodeState.START
        self.goal.state = NodeState.GOAL

    def clear_all(self):
        for row in self.nodes:
            for node in row:
                node.reset_all()
        self.start.state = NodeState.START
        self.goal.state = NodeState.GOAL

    def fill_walls(self):
        for row in self.nodes:
            for node in row:
                if node not in (self.start, self.goal):
                    node.state = NodeState.WALL
                    node.weight = 1.0

    def to_dict(self):
        walls = []
        weights = []
        for r in range(self.rows):
            for c in range(self.cols):
                n = self.nodes[r][c]
                if n.state == NodeState.WALL:
                    walls.append([r, c])
                elif n.weight > 1.0:
                    weights.append([r, c])
        return {
            "rows": self.rows,
            "cols": self.cols,
            "start": [self.start.row, self.start.col],
            "goal": [self.goal.row, self.goal.col],
            "walls": walls,
            "weights": weights,
        }

    def load_dict(self, data: dict):
        self.clear_all()
        self.set_start(*data["start"])
        self.set_goal(*data["goal"])
        for r, c in data.get("walls", []):
            self.set_wall(r, c)
        for r, c in data.get("weights", []):
            self.set_weight(r, c)