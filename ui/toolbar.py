"""Top action toolbar with larger buttons."""

import pygame
from ui.buttons import Button


class Toolbar:
    def __init__(self, width: int, height: int):
        self.rect = pygame.Rect(0, 0, width, height)
        bh = 50
        by = (height - bh) // 2

        self.btn_run = Button(pygame.Rect(436, by, 140, bh), "▶ Run", accent=True)
        self.btn_pause = Button(pygame.Rect(588, by, 130, bh), "⏸ Pause")
        self.btn_clear_path = Button(pygame.Rect(730, by, 140, bh), "Clear Path")
        self.btn_clear_all = Button(pygame.Rect(882, by, 130, bh), "Clear All")
        self.btn_benchmark = Button(pygame.Rect(1024, by, 150, bh), "Benchmark")
        self.btn_theme = Button(pygame.Rect(width - 170, by, 150, bh), "Theme ↻")
        self.buttons = [
            self.btn_run, self.btn_pause, self.btn_clear_path,
            self.btn_clear_all, self.btn_benchmark, self.btn_theme
        ]

    def draw(self, surface, colors: dict, theme):
        pygame.draw.rect(surface, colors["panel"], self.rect)
        pygame.draw.line(
            surface,
            colors["panel_border"],
            (0, self.rect.bottom),
            (self.rect.right, self.rect.bottom),
            2,
        )

        title = theme.font_title.render("AI Pathfinding Studio", True, colors["accent"])
        surface.blit(title, title.get_rect(midleft=(24, self.rect.centery)))

        for btn in self.buttons:
            btn.draw(surface, colors, theme.font_sm)