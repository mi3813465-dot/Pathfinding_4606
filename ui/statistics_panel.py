"""Live metrics readout card in the sidebar."""

import pygame
from utils.helpers import format_ms


def draw_statistics(surface, rect: pygame.Rect, metrics, colors: dict, font_xs, font_sm):
    pygame.draw.rect(surface, colors["bg"], rect, border_radius=8)
    pygame.draw.rect(surface, colors["panel_border"], rect, width=1, border_radius=8)

    rows = [
        ("Status", metrics.status),
        ("Expanded", str(metrics.nodes_expanded)),
        ("Frontier", str(metrics.frontier_size)),
        ("Path Len", str(metrics.path_length)),
        ("Path Cost", f"{metrics.path_cost:.2f}"),
        ("Time", format_ms(metrics.elapsed_sec)),
    ]

    y = rect.y + 12
    for key, val in rows:
        k_surf = font_xs.render(key, True, colors["text_muted"])
        v_surf = font_sm.render(val, True, colors["text"])
        surface.blit(k_surf, (rect.x + 12, y))
        surface.blit(v_surf, (rect.right - v_surf.get_width() - 12, y - 1))
        y += 24