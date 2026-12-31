"""Greedy Best-First Search."""

import heapq
from algorithms.heuristics import calculate_heuristic
from core.path_reconstruction import reconstruct_path


def search(grid, heuristic_name: str, allow_diagonal: bool = False):
    start, goal = grid.start, grid.goal
    start.g = 0.0
    start.h = calculate_heuristic(start, goal, heuristic_name)
    start.f = start.h
    counter = 0
    pq = [(start.h, counter, start)]
    visited = {start}
    expanded = 0
    max_frontier = 1

    while pq:
        _, _, current = heapq.heappop(pq)
        expanded += 1
        yield {"type": "visit", "node": current, "expanded": expanded, "frontier": len(pq)}

        if current == goal:
            yield {
                "type": "done",
                "found": True,
                "path": reconstruct_path(goal),
                "expanded": expanded,
                "max_frontier": max_frontier,
                "cost": goal.g,
            }
            return

        for neighbor, move_cost in grid.get_neighbors(current, allow_diagonal):
            if neighbor not in visited:
                visited.add(neighbor)
                neighbor.parent = current
                neighbor.g = current.g + move_cost
                neighbor.h = calculate_heuristic(neighbor, goal, heuristic_name)
                neighbor.f = neighbor.h
                counter += 1
                heapq.heappush(pq, (neighbor.h, counter, neighbor))
                max_frontier = max(max_frontier, len(pq))
                yield {"type": "open", "node": neighbor, "expanded": expanded, "frontier": len(pq)}

    yield {
        "type": "done",
        "found": False,
        "path": [],
        "expanded": expanded,
        "max_frontier": max_frontier,
        "cost": 0.0,
    }