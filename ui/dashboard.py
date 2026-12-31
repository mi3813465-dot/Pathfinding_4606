"""Main dashboard combining toolbar, sidebar, and grid visualizer."""

import pygame
import config
from ui.theme import UITheme
from ui.toolbar import Toolbar
from ui.sidebar import Sidebar
from visualization.visualizer import GridVisualizer


class Dashboard:
    def __init__(self):
        self.theme = UITheme()
        self.toolbar = Toolbar(config.WINDOW_WIDTH, config.TOOLBAR_HEIGHT)
        self.sidebar = Sidebar(
            config.SIDEBAR_WIDTH,
            config.TOOLBAR_HEIGHT,
            config.WINDOW_HEIGHT - config.TOOLBAR_HEIGHT,
        )
        self.grid_rect = pygame.Rect(
            config.GRID_AREA_X,
            config.GRID_AREA_Y,
            config.GRID_AREA_WIDTH,
            config.GRID_AREA_HEIGHT,
        )
        self.visualizer = GridVisualizer(self.grid_rect)

    def draw(self, surface, grid, colors: dict, metrics, status_text: str):
        win_w, win_h = surface.get_size()
        self.sidebar.rect.height = win_h - config.TOOLBAR_HEIGHT
        self.toolbar.rect.width = win_w
        self.toolbar.btn_theme.rect.x = win_w - 156

        surface.fill(colors["bg"])
        self.visualizer.draw(surface, grid, colors)
        self.sidebar.draw(surface, colors, self.theme, metrics)
        self.toolbar.draw(surface, colors, self.theme)

        # Bottom status bar anchored to actual window bottom
        bar_rect = pygame.Rect(
            config.SIDEBAR_WIDTH,
            win_h - config.STATUS_HEIGHT,
            win_w - config.SIDEBAR_WIDTH,
            config.STATUS_HEIGHT,
        )
        pygame.draw.rect(surface, colors["panel"], bar_rect)
        pygame.draw.line(
            surface,
            colors["panel_border"],
            (bar_rect.left, bar_rect.top),
            (bar_rect.right, bar_rect.top),
            1,
        )
        s_surf = self.theme.font_xs.render(status_text, True, colors["text_muted"])
        surface.blit(s_surf, (bar_rect.x + 16, bar_rect.y + 11))