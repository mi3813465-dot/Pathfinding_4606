"""Uniform Cost Search / Dijkstra's Algorithm."""

import heapq
from core.path_reconstruction import reconstruct_path


def search(grid, allow_diagonal: bool = False):
    start, goal = grid.start, grid.goal
    start.g = 0.0
    start.f = 0.0
    counter = 0
    pq = [(0.0, counter, start)]
    closed = set()
    expanded = 0
    max_frontier = 1

    while pq:
        _, _, current = heapq.heappop(pq)
        if current in closed:
            continue
        closed.add(current)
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
            if neighbor in closed:
                continue
            tentative_g = current.g + move_cost
            if tentative_g < neighbor.g:
                neighbor.parent = current
                neighbor.g = tentative_g
                neighbor.f = tentative_g
                counter += 1
                heapq.heappush(pq, (neighbor.f, counter, neighbor))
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