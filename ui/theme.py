"""Font management for the UI."""

import pygame


class UITheme:
    def __init__(self):
        pygame.font.init()
        self.font_title = pygame.font.SysFont("dejavusans", 24, bold=True)
        self.font_md = pygame.font.SysFont("dejavusans", 18, bold=True)
        self.font_sm = pygame.font.SysFont("dejavusans", 16, bold=True)
        self.font_xs = pygame.font.SysFont("dejavusans", 14)