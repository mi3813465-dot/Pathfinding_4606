"""Left sidebar with larger controls, tools, mazes, and metrics."""

import pygame
from ui.buttons import Button
from ui.dropdown import CycleDropdown
from ui.slider import Slider
from ui.statistics_panel import draw_statistics
from utils.constants import AlgorithmType, HeuristicType, MazeType, EditTool


class Sidebar:
    def __init__(self, width: int, top: int, height: int):
        self.rect = pygame.Rect(0, top, width, height)
        x = 24
        w = width - 48

        self.dd_algo = CycleDropdown(
            pygame.Rect(x, top + 40, w, 46), "ALGORITHM", [a.value for a in AlgorithmType]
        )
        self.dd_heuristic = CycleDropdown(
            pygame.Rect(x, top + 122, w, 46), "HEURISTIC", [h.value for h in HeuristicType]
        )
        self.dd_maze = CycleDropdown(
            pygame.Rect(x, top + 204, w, 46), "MAZE GENERATOR", [m.value for m in MazeType]
        )
        self.btn_gen_maze = Button(pygame.Rect(x, top + 262, w, 42), "Generate Maze")

        self.slider_speed = Slider(
            pygame.Rect(x, top + 340, w, 24), "Speed (steps/s)", 1, 240, 60, "{:.0f}"
        )
        self.slider_weight = Slider(
            pygame.Rect(x, top + 400, w, 24), "Weighted A* (w)", 1.0, 5.0, 1.5, "{:.1f}"
        )
        self.btn_diag = Button(pygame.Rect(x, top + 442, w, 38), "Diagonal Move: OFF")

        # Edit Tool Buttons
        self.tool_buttons = []
        tools = [EditTool.WALL, EditTool.ERASE, EditTool.WEIGHT, EditTool.START, EditTool.GOAL]
        ty = top + 516
        for i, tool in enumerate(tools):
            bx = x + (i % 2) * (w // 2 + 6)
            by = ty + (i // 2) * 44
            bw = w // 2 - 6 if i < 4 else w
            btn = Button(pygame.Rect(bx, by, bw, 36), tool.value)
            btn.active = (tool == EditTool.WALL)
            self.tool_buttons.append((tool, btn))

        self.stats_rect = pygame.Rect(x, top + 678, w, 196)

    def draw(self, surface, colors: dict, theme, metrics):
        pygame.draw.rect(surface, colors["panel"], self.rect)
        pygame.draw.line(
            surface,
            colors["panel_border"],
            (self.rect.right, self.rect.top),
            (self.rect.right, self.rect.bottom),
            2,
        )

        self.dd_algo.draw(surface, colors, theme.font_xs, theme.font_sm)
        self.dd_heuristic.draw(surface, colors, theme.font_xs, theme.font_sm)
        self.dd_maze.draw(surface, colors, theme.font_xs, theme.font_sm)
        self.btn_gen_maze.draw(surface, colors, theme.font_sm)

        self.slider_speed.draw(surface, colors, theme.font_xs)
        self.slider_weight.draw(surface, colors, theme.font_xs)
        self.btn_diag.draw(surface, colors, theme.font_sm)

        lbl = theme.font_xs.render("DRAW TOOL", True, colors["text_muted"])
        surface.blit(lbl, (24, self.rect.top + 494))
        for _, btn in self.tool_buttons:
            btn.draw(surface, colors, theme.font_sm)

        lbl_stats = theme.font_xs.render("LIVE METRICS", True, colors["text_muted"])
        surface.blit(lbl_stats, (24, self.stats_rect.y - 22))
        draw_statistics(surface, self.stats_rect, metrics, colors, theme.font_xs, theme.font_sm)