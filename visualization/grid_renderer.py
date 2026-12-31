"""Renders the pathfinding grid with smooth rounded tiles."""

import pygame
from utils.constants import NodeState


def render_grid(surface, grid, rect: pygame.Rect, colors: dict):
    pygame.draw.rect(surface, colors["panel"], rect, border_radius=8)

    cell_w = rect.width / grid.cols
    cell_h = rect.height / grid.rows

    state_color_map = {
        NodeState.EMPTY: colors["empty"],
        NodeState.WALL: colors["wall"],
        NodeState.WEIGHT: colors["weight"],
        NodeState.START: colors["start"],
        NodeState.GOAL: colors["goal"],
        NodeState.OPEN: colors["open"],
        NodeState.CLOSED: colors["closed"],
        NodeState.PATH: colors["path"],
    }

    for r in range(grid.rows):
        for c in range(grid.cols):
            node = grid.nodes[r][c]
            x = rect.x + c * cell_w
            y = rect.y + r * cell_h
            base_rect = pygame.Rect(x, y, cell_w, cell_h)

            pygame.draw.rect(surface, colors["empty"], base_rect)
            if node.state != NodeState.EMPTY:
                color = state_color_map.get(node.state, colors["empty"])
                p = node.anim_progress
                scale = 0.35 + 0.65 * p
                w = max(1, cell_w * scale - 1)
                h = max(1, cell_h * scale - 1)
                draw_rect = pygame.Rect(
                    x + (cell_w - w) / 2,
                    y + (cell_h - h) / 2,
                    w,
                    h,
                )
                radius = 4 if node.state in (NodeState.START, NodeState.GOAL, NodeState.PATH) else 2
                pygame.draw.rect(surface, color, draw_rect, border_radius=radius)

            pygame.draw.rect(surface, colors["grid_line"], base_rect, width=1)

    pygame.draw.rect(surface, colors["panel_border"], rect, width=2, border_radius=8)