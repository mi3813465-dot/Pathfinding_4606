"""Compact cycling selector dropdown button."""

import pygame


class CycleDropdown:
    def __init__(self, rect: pygame.Rect, label: str, options: list[str], index: int = 0):
        self.rect = rect
        self.label = label
        self.options = options
        self.index = index
        self.hovered = False

    @property
    def value(self) -> str:
        return self.options[self.index]

    def handle_event(self, event) -> bool:
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.index = (self.index + 1) % len(self.options)
                return True
        return False

    def draw(self, surface, colors: dict, font_xs, font_sm):
        lbl = font_xs.render(self.label, True, colors["text_muted"])
        surface.blit(lbl, (self.rect.x, self.rect.y - 16))

        bg = colors["panel_border"] if self.hovered else colors["bg"]
        pygame.draw.rect(surface, bg, self.rect, border_radius=6)
        pygame.draw.rect(surface, colors["accent"] if self.hovered else colors["panel_border"], self.rect, width=1, border_radius=6)

        val_surf = font_sm.render(f"{self.value}  ▾", True, colors["text"])
        surface.blit(val_surf, val_surf.get_rect(midleft=(self.rect.x + 10, self.rect.centery)))