"""Thin wrapper coordinating grid rendering and animation updates."""

from visualization.animation import update_animations
from visualization.grid_renderer import render_grid


class GridVisualizer:
    def __init__(self, grid_rect):
        self.grid_rect = grid_rect

    def update(self, grid, dt: float):
        update_animations(grid, dt)

    def draw(self, surface, grid, colors: dict):
        render_grid(surface, grid, self.grid_rect, colors)