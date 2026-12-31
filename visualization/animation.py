"""Smooth cell pop-in animation helper."""


def update_animations(grid, dt: float, speed: float = 7.0):
    for row in grid.nodes:
        for node in row:
            if node.anim_progress < 1.0:
                node.anim_progress = min(1.0, node.anim_progress + dt * speed)