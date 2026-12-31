"""Draggable horizontal UI slider."""

import pygame
from utils.helpers import clamp


class Slider:
    def __init__(self, rect: pygame.Rect, label: str, min_val: float, max_val: float, value: float, fmt: str = "{:.0f}"):
        self.rect = rect
        self.label = label
        self.min_val = min_val
        self.max_val = max_val
        self.value = value
        self.fmt = fmt
        self.dragging = False

    def _set_from_x(self, x: int):
        ratio = clamp((x - self.rect.x) / self.rect.width, 0.0, 1.0)
        self.value = self.min_val + ratio * (self.max_val - self.min_val)

    def handle_event(self, event) -> bool:
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.inflate(10, 14).collidepoint(event.pos):
                self.dragging = True
                self._set_from_x(event.pos[0])
                return True
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.dragging = False
        elif event.type == pygame.MOUSEMOTION and self.dragging:
            self._set_from_x(event.pos[0])
            return True
        return False

    def draw(self, surface, colors: dict, font_xs):
        lbl = font_xs.render(f"{self.label}: {self.fmt.format(self.value)}", True, colors["text_muted"])
        surface.blit(lbl, (self.rect.x, self.rect.y - 18))

        track_rect = pygame.Rect(self.rect.x, self.rect.centery - 3, self.rect.width, 6)
        pygame.draw.rect(surface, colors["bg"], track_rect, border_radius=3)

        ratio = (self.value - self.min_val) / (self.max_val - self.min_val)
        fill_rect = pygame.Rect(self.rect.x, self.rect.centery - 3, int(self.rect.width * ratio), 6)
        pygame.draw.rect(surface, colors["accent"], fill_rect, border_radius=3)

        knob_x = int(self.rect.x + self.rect.width * ratio)
        pygame.draw.circle(surface, colors["text"], (knob_x, self.rect.centery), 7)
        pygame.draw.circle(surface, colors["accent"], (knob_x, self.rect.centery), 5)