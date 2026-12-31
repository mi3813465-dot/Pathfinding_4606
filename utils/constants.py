"""Core constants and enums for the visualizer."""

from enum import Enum


class NodeState(Enum):
    EMPTY = 0
    WALL = 1
    START = 2
    GOAL = 3
    OPEN = 4       # In frontier / priority queue
    CLOSED = 5     # Visited / expanded
    PATH = 6       # Final shortest path
    WEIGHT = 7     # Mud / high-cost terrain


class EditTool(Enum):
    WALL = "Wall"
    ERASE = "Erase"
    WEIGHT = "Weight (5x)"
    START = "Set Start"
    GOAL = "Set Goal"


class AlgorithmType(Enum):
    ASTAR = "A* Search"
    WEIGHTED_ASTAR = "Weighted A*"
    DIJKSTRA = "UCS / Dijkstra"
    GREEDY = "Greedy Best-First"
    BFS = "Breadth-First (BFS)"
    DFS = "Depth-First (DFS)"


class HeuristicType(Enum):
    MANHATTAN = "Manhattan"
    EUCLIDEAN = "Euclidean"
    CHEBYSHEV = "Chebyshev"
    OCTILE = "Octile"


class MazeType(Enum):
    RANDOM = "Random Obstacles"
    RECURSIVE_BACKTRACK = "Recursive Backtracking"
    PRIM = "Prim's Algorithm"
    RECURSIVE_DIVISION = "Recursive Division"


# Movement Directions
DIRS_4 = [(-1, 0), (1, 0), (0, -1), (0, 1)]
DIRS_8 = [
    (-1, 0), (1, 0), (0, -1), (0, 1),
    (-1, -1), (-1, 1), (1, -1), (1, 1)
]

WEIGHT_COST = 5.0