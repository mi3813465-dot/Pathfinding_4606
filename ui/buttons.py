"""Reusable interactive UI button."""

import pygame


class Button:
    def __init__(self, rect: pygame.Rect, label: str, accent: bool = False):
        self.rect = rect
        self.label = label
        self.accent = accent
        self.hovered = False
        self.active = False

    def handle_event(self, event) -> bool:
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                return True
        return False

    def draw(self, surface, colors: dict, font):
        if self.accent or self.active:
            bg = colors["accent_hover"] if self.hovered else colors["accent"]
            fg = (255, 255, 255)
        else:
            bg = colors["panel_border"] if self.hovered else colors["bg"]
            fg = colors["text"]

        pygame.draw.rect(surface, bg, self.rect, border_radius=6)
        pygame.draw.rect(surface, colors["panel_border"], self.rect, width=1, border_radius=6)
        text_surf = font.render(self.label, True, fg)
        surface.blit(text_surf, text_surf.get_rect(center=self.rect.center))