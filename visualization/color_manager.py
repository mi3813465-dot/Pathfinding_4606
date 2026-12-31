"""Multi-theme color palettes for the visualizer."""

THEMES = {
    "Cyber Slate": {
        "bg": (11, 15, 25),
        "panel": (18, 24, 38),
        "panel_border": (38, 49, 71),
        "grid_line": (25, 34, 52),
        "text": (226, 232, 240),
        "text_muted": (148, 163, 184),
        "accent": (56, 189, 248),
        "accent_hover": (14, 165, 233),
        "empty": (15, 21, 34),
        "wall": (45, 58, 82),
        "weight": (88, 63, 35),
        "start": (34, 197, 94),
        "goal": (244, 63, 94),
        "open": (56, 189, 248),
        "closed": (79, 70, 229),
        "path": (250, 204, 21),
    },
    "Emerald Night": {
        "bg": (9, 19, 16),
        "panel": (14, 29, 24),
        "panel_border": (29, 59, 49),
        "grid_line": (20, 42, 35),
        "text": (236, 253, 245),
        "text_muted": (134, 181, 164),
        "accent": (16, 185, 129),
        "accent_hover": (5, 150, 105),
        "empty": (12, 24, 20),
        "wall": (39, 68, 58),
        "weight": (94, 72, 32),
        "start": (52, 211, 153),
        "goal": (251, 113, 133),
        "open": (45, 212, 191),
        "closed": (15, 118, 110),
        "path": (253, 224, 71),
    },
    "Light Studio": {
        "bg": (241, 245, 249),
        "panel": (255, 255, 255),
        "panel_border": (203, 213, 225),
        "grid_line": (226, 232, 240),
        "text": (15, 23, 42),
        "text_muted": (100, 116, 139),
        "accent": (37, 99, 235),
        "accent_hover": (29, 78, 216),
        "empty": (255, 255, 255),
        "wall": (51, 65, 85),
        "weight": (217, 168, 108),
        "start": (22, 163, 74),
        "goal": (225, 29, 72),
        "open": (96, 165, 250),
        "closed": (165, 180, 252),
        "path": (245, 158, 11),
    },
}


class ColorManager:
    def __init__(self, theme_name: str = "Cyber Slate"):
        self.theme_names = list(THEMES.keys())
        self.theme_name = theme_name if theme_name in THEMES else self.theme_names[0]

    @property
    def colors(self) -> dict:
        return THEMES[self.theme_name]

    def set_theme(self, theme_name: str):
        if theme_name in THEMES:
            self.theme_name = theme_name

    def next_theme(self) -> str:
        idx = (self.theme_names.index(self.theme_name) + 1) % len(self.theme_names)
        self.theme_name = self.theme_names[idx]
        return self.theme_name