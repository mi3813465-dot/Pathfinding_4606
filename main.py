"""Main entry point for AI Pathfinding Visualizer."""

import time
import pygame
import config
from core.grid import Grid
from core.pathfinder import create_search_generator
from core.event_handler import grid_cell_from_mouse
from visualization.color_manager import ColorManager
from ui.dashboard import Dashboard
from analysis.metrics import SearchMetrics
from analysis.benchmark import run_benchmark
from analysis.comparison import format_comparison_table
from analysis.charts import save_benchmark_chart
from maze import random_maze, recursive_backtracking, prim_maze, recursive_division
from utils.constants import AlgorithmType, MazeType, EditTool, NodeState


def get_enum_by_value(enum_cls, value: str):
    for item in enum_cls:
        if item.value == value:
            return item
    return list(enum_cls)[0]


def main():
    pygame.init()
    screen = pygame.display.set_mode(
        (config.WINDOW_WIDTH, config.WINDOW_HEIGHT),
        pygame.RESIZABLE,
    )
    pygame.display.set_caption(config.TITLE)
    clock = pygame.time.Clock()

    grid = Grid(config.DEFAULT_ROWS, config.DEFAULT_COLS)
    color_mgr = ColorManager(config.DEFAULT_THEME)
    dashboard = Dashboard()
    metrics = SearchMetrics()

    current_tool = EditTool.WALL
    allow_diagonal = False
    search_gen = None
    running_search = False
    paused = False
    step_accum = 0.0
    search_start_time = 0.0
    drawing_left = False
    drawing_right = False
    status_text = "Left-click/drag to draw • Right-click/drag to erase • Press Run to visualize"

    def start_search():
        nonlocal search_gen, running_search, paused, step_accum, search_start_time, status_text
        grid.clear_search()
        algo = get_enum_by_value(AlgorithmType, dashboard.sidebar.dd_algo.value)
        heur = dashboard.sidebar.dd_heuristic.value
        weight = dashboard.sidebar.slider_weight.value
        metrics.reset()
        metrics.algorithm = algo.value
        metrics.heuristic = heur
        search_gen = create_search_generator(grid, algo, heur, allow_diagonal, weight)
        running_search = True
        paused = False
        step_accum = 0.0
        search_start_time = time.perf_counter()
        status_text = f"Running {algo.value} ({heur})..."

    def apply_tool(cell, erase_override=False):
        r, c = cell
        if erase_override or current_tool == EditTool.ERASE:
            grid.erase(r, c)
        elif current_tool == EditTool.WALL:
            grid.set_wall(r, c)
        elif current_tool == EditTool.WEIGHT:
            grid.set_weight(r, c)
        elif current_tool == EditTool.START:
            grid.set_start(r, c)
        elif current_tool == EditTool.GOAL:
            grid.set_goal(r, c)

    running = True
    while running:
        dt = clock.tick(config.FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.VIDEORESIZE:
                screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
                dashboard.grid_rect = pygame.Rect(
                    config.GRID_AREA_X,
                    config.GRID_AREA_Y,
                    max(200, event.w - config.SIDEBAR_WIDTH - config.GRID_PADDING * 2),
                    max(200, event.h - config.TOOLBAR_HEIGHT - config.STATUS_HEIGHT - config.GRID_PADDING * 2),
                )
                dashboard.visualizer.grid_rect = dashboard.grid_rect
                dashboard.toolbar.rect.width = event.w
                dashboard.toolbar.btn_theme.rect.x = event.w - 148

            # Toolbar clicks
            if dashboard.toolbar.btn_run.handle_event(event):
                start_search()
            if dashboard.toolbar.btn_pause.handle_event(event) and running_search:
                paused = not paused
                dashboard.toolbar.btn_pause.label = "▶ Resume" if paused else "⏸ Pause"
            if dashboard.toolbar.btn_clear_path.handle_event(event):
                running_search = False
                search_gen = None
                grid.clear_search()
                metrics.status = "Ready"
                status_text = "Path cleared."
            if dashboard.toolbar.btn_clear_all.handle_event(event):
                running_search = False
                search_gen = None
                grid.clear_all()
                metrics.status = "Ready"
                status_text = "Grid cleared."
            if dashboard.toolbar.btn_benchmark.handle_event(event):
                running_search = False
                results = run_benchmark(
                    grid,
                    dashboard.sidebar.dd_heuristic.value,
                    allow_diagonal,
                    dashboard.sidebar.slider_weight.value,
                )
                print("\n" + format_comparison_table(results) + "\n")
                chart_path = save_benchmark_chart(results)
                status_text = f"Benchmark complete! Table printed in terminal & saved {chart_path}"
            if dashboard.toolbar.btn_theme.handle_event(event):
                name = color_mgr.next_theme()
                status_text = f"Theme switched to {name}"

            # Sidebar controls
            dashboard.sidebar.dd_algo.handle_event(event)
            dashboard.sidebar.dd_heuristic.handle_event(event)
            dashboard.sidebar.dd_maze.handle_event(event)
            dashboard.sidebar.slider_speed.handle_event(event)
            dashboard.sidebar.slider_weight.handle_event(event)

            if dashboard.sidebar.btn_diag.handle_event(event):
                allow_diagonal = not allow_diagonal
                dashboard.sidebar.btn_diag.label = f"Diagonal Move: {'ON' if allow_diagonal else 'OFF'}"

            if dashboard.sidebar.btn_gen_maze.handle_event(event):
                running_search = False
                search_gen = None
                maze_type = get_enum_by_value(MazeType, dashboard.sidebar.dd_maze.value)
                if maze_type == MazeType.RANDOM:
                    random_maze.generate(grid)
                elif maze_type == MazeType.RECURSIVE_BACKTRACK:
                    recursive_backtracking.generate(grid)
                elif maze_type == MazeType.PRIM:
                    prim_maze.generate(grid)
                elif maze_type == MazeType.RECURSIVE_DIVISION:
                    recursive_division.generate(grid)
                status_text = f"Generated maze: {maze_type.value}"

            for tool, btn in dashboard.sidebar.tool_buttons:
                if btn.handle_event(event):
                    current_tool = tool
                    for _, b in dashboard.sidebar.tool_buttons:
                        b.active = False
                    btn.active = True

            # Grid mouse drawing
            if event.type == pygame.MOUSEBUTTONDOWN and not running_search:
                cell = grid_cell_from_mouse(event.pos, dashboard.grid_rect, grid.rows, grid.cols)
                if cell:
                    if event.button == 1:
                        drawing_left = True
                        apply_tool(cell)
                    elif event.button == 3:
                        drawing_right = True
                        apply_tool(cell, erase_override=True)
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    drawing_left = False
                elif event.button == 3:
                    drawing_right = False
            elif event.type == pygame.MOUSEMOTION and not running_search:
                if drawing_left or drawing_right:
                    cell = grid_cell_from_mouse(event.pos, dashboard.grid_rect, grid.rows, grid.cols)
                    if cell:
                        apply_tool(cell, erase_override=drawing_right)

        # Advance search generator
        if running_search and not paused and search_gen is not None:
            speed = dashboard.sidebar.slider_speed.value
            step_accum += dt * speed
            steps_to_run = int(step_accum)
            step_accum -= steps_to_run

            for _ in range(steps_to_run):
                try:
                    info = next(search_gen)
                    metrics.elapsed_sec = time.perf_counter() - search_start_time
                    if info["type"] == "open":
                        node = info["node"]
                        if node not in (grid.start, grid.goal):
                            node.state = NodeState.OPEN
                            node.trigger_anim()
                        metrics.nodes_expanded = info["expanded"]
                        metrics.frontier_size = info["frontier"]
                    elif info["type"] == "visit":
                        node = info["node"]
                        if node not in (grid.start, grid.goal):
                            node.state = NodeState.CLOSED
                            node.trigger_anim()
                        metrics.nodes_expanded = info["expanded"]
                        metrics.frontier_size = info["frontier"]
                    elif info["type"] == "done":
                        running_search = False
                        search_gen = None
                        metrics.nodes_expanded = info["expanded"]
                        if info["found"]:
                            path = info["path"]
                            for n in path:
                                if n not in (grid.start, grid.goal):
                                    n.state = NodeState.PATH
                                    n.trigger_anim()
                            metrics.path_length = len(path)
                            metrics.path_cost = info["cost"]
                            metrics.status = "Path Found!"
                            status_text = (
                                f"Path found! Length: {len(path)} | "
                                f"Cost: {info['cost']:.2f} | Expanded: {info['expanded']}"
                            )
                        else:
                            metrics.status = "No Path"
                            status_text = "No path exists between Start and Goal."
                        break
                except StopIteration:
                    running_search = False
                    search_gen = None
                    break

        dashboard.visualizer.update(grid, dt)
        dashboard.draw(screen, grid, color_mgr.colors, metrics, status_text)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()