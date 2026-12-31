"""Unified factory & runner for all pathfinding algorithms."""

from algorithms import bfs, dfs, ucs, greedy, astar, weighted_astar
from utils.constants import AlgorithmType


def create_search_generator(
    grid,
    algorithm: AlgorithmType,
    heuristic_name: str,
    allow_diagonal: bool = False,
    weight: float = 1.5,
):
    if algorithm == AlgorithmType.BFS:
        return bfs.search(grid, allow_diagonal)
    if algorithm == AlgorithmType.DFS:
        return dfs.search(grid, allow_diagonal)
    if algorithm == AlgorithmType.DIJKSTRA:
        return ucs.search(grid, allow_diagonal)
    if algorithm == AlgorithmType.GREEDY:
        return greedy.search(grid, heuristic_name, allow_diagonal)
    if algorithm == AlgorithmType.ASTAR:
        return astar.search(grid, heuristic_name, allow_diagonal)
    if algorithm == AlgorithmType.WEIGHTED_ASTAR:
        return weighted_astar.search(grid, heuristic_name, allow_diagonal, weight)
    raise ValueError(f"Unsupported algorithm: {algorithm}")