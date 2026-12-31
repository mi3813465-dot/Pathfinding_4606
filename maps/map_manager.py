"""Save and load custom & predefined maps."""

import json
import os


class MapManager:
    def __init__(self, predefined_path: str = "maps/predefined_maps.json"):
        self.predefined_path = predefined_path

    def load_predefined(self) -> dict:
        if not os.path.exists(self.predefined_path):
            return {}
        with open(self.predefined_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def save_map(self, grid, filepath: str):
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(grid.to_dict(), f, indent=2)

    def load_map(self, grid, filepath: str):
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        grid.load_dict(data)