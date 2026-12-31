"""Data structure for tracking search metrics."""

from dataclasses import dataclass


@dataclass
class SearchMetrics:
    algorithm: str = "-"
    heuristic: str = "-"
    status: str = "Ready"
    nodes_expanded: int = 0
    frontier_size: int = 0
    max_frontier: int = 0
    path_length: int = 0
    path_cost: float = 0.0
    elapsed_sec: float = 0.0

    def reset(self):
        self.status = "Running..."
        self.nodes_expanded = 0
        self.frontier_size = 0
        self.max_frontier = 0
        self.path_length = 0
        self.path_cost = 0.0
        self.elapsed_sec = 0.0