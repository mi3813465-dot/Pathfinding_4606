"""Depth-First Search (Uninformed Stack Traversal)."""

from core.path_reconstruction import reconstruct_path


def search(grid, allow_diagonal: bool = False):
    start, goal = grid.start, grid.goal
    stack = [start]
    visited = {start}
    start.g = 0.0
    expanded = 0
    max_frontier = 1

    while stack:
        current = stack.pop()
        expanded += 1
        yield {"type": "visit", "node": current, "expanded": expanded, "frontier": len(stack)}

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
                stack.append(neighbor)
                max_frontier = max(max_frontier, len(stack))
                yield {"type": "open", "node": neighbor, "expanded": expanded, "frontier": len(stack)}

    yield {
        "type": "done",
        "found": False,
        "path": [],
        "expanded": expanded,
        "max_frontier": max_frontier,
        "cost": 0.0,
    }