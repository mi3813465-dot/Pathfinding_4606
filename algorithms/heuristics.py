"""Distance heuristics for informed search algorithms."""

import math
from utils.constants import HeuristicType


def calculate_heuristic(a, b, heuristic_name: str) -> float:
    dx = abs(a.row - b.row)
    dy = abs(a.col - b.col)

    if heuristic_name == HeuristicType.MANHATTAN.value:
        return dx + dy
    if heuristic_name == HeuristicType.EUCLIDEAN.value:
        return math.hypot(dx, dy)
    if heuristic_name == HeuristicType.CHEBYSHEV.value:
        return max(dx, dy)
    if heuristic_name == HeuristicType.OCTILE.value:
        d_min = min(dx, dy)
        d_max = max(dx, dy)
        return (math.sqrt(2) - 1) * d_min + d_max
    return dx + dy