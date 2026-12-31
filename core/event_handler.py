"""Mouse & keyboard input translation helpers."""

import pygame


def grid_cell_from_mouse(pos, rect: pygame.Rect, rows: int, cols: int):
    mx, my = pos
    if not rect.collidepoint(mx, my):
        return None
    cell_w = rect.width / cols
    cell_h = rect.height / rows
    col = int((mx - rect.x) / cell_w)
    row = int((my - rect.y) / cell_h)
    if 0 <= row < rows and 0 <= col < cols:
        return (row, col)
    return None