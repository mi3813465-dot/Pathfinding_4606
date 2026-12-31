"""Validation utilities for grid coordinates and settings."""


def is_in_bounds(row: int, col: int, rows: int, cols: int) -> bool:
    return 0 <= row < rows and 0 <= col < cols


def is_valid_grid_size(rows: int, cols: int) -> bool:
    return 5 <= rows <= 100 and 5 <= cols <= 120