"""Reconstructs the final path from goal back to start."""

from core.node import Node


def reconstruct_path(goal_node: Node) -> list[Node]:
    path = []
    curr = goal_node
    while curr is not None:
        path.append(curr)
        curr = curr.parent
    path.reverse()
    return path