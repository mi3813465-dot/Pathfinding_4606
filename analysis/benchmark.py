"""Headless benchmarking across all algorithms."""

import time
from core.pathfinder import create_search_generator
from utils.constants import AlgorithmType


def run_benchmark(grid, heuristic_name: str, allow_diagonal: bool = False, weight: float = 1.5):
    results = []
    for algo in AlgorithmType:
        grid.clear_search()
        t0 = time.perf_counter()
        gen = create_search_generator(grid, algo, heuristic_name, allow_diagonal, weight)
        done_info = None
        for step in gen:
            if step["type"] == "done":
                done_info = step
                break
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        results.append({
            "algorithm": algo.value,
            "found": done_info["found"] if done_info else False,
            "expanded": done_info["expanded"] if done_info else 0,
            "path_length": len(done_info["path"]) if done_info else 0,
            "cost": round(done_info["cost"], 2) if done_info else 0.0,
            "time_ms": round(elapsed_ms, 2),
        })
    grid.clear_search()
    return results