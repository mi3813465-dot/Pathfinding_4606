# AI Pathfinding Visualizer — Studio Edition

An interactive, modular desktop application built with **Python**, **Pygame-CE**, and **Matplotlib** to visualize, compare, and benchmark classical and informed AI search algorithms in real time.

## Key Features

- **6 Pathfinding Algorithms:** BFS, DFS, UCS / Dijkstra, Greedy Best-First Search, A* Search, and Weighted A*.
- **4 Heuristics:** Manhattan, Euclidean, Chebyshev, and Octile.
- **4 Maze Generators:** Random Obstacles, Recursive Backtracking (DFS), Prim's Algorithm, and Recursive Division.
- **Interactive Grid Tools:** Draw/erase walls, paint 5x weighted terrain (mud), reposition Start/Goal nodes, and toggle Diagonal Movement (with corner-cutting prevention).
- **Real-Time Studio UI:** Responsive resizable window, smooth pop-in animations, adjustable speed & weight sliders, live metrics panel, and 3 switchable themes (`Cyber Slate`, `Emerald Night`, `Light Studio`).
- **Headless Benchmarking:** Compare all 6 algorithms on the same maze with a terminal summary table and auto-saved Matplotlib chart (`benchmark_results.png`).

## Algorithms Overview

| Algorithm | Data Structure | Evaluation Formula | Optimal? |
| :--- | :--- | :--- | :--- |
| **BFS** | Queue (`deque` FIFO) | Unweighted steps | Yes (unweighted) |
| **DFS** | Stack (`list` LIFO) | Deepest path first | No |
| **UCS / Dijkstra** | Min-Heap (`heapq`) | f(n) = g(n) | Yes |
| **Greedy Best-First** | Min-Heap (`heapq`) | f(n) = h(n) | No |
| **A* Search** | Min-Heap (`heapq`) | f(n) = g(n) + h(n) | Yes (admissible h) |
| **Weighted A*** | Min-Heap (`heapq`) | f(n) = g(n) + w * h(n) | Sub-optimal (faster) |

## Setup & Run

1. Clone the repository:
   `git clone https://github.com/mi3813465-dot/Pathfinding_4606.git`
2. Go to the project folder:
   `cd Pathfinding_4606`
3. Create and activate a virtual environment:
   `python3 -m venv venv && source venv/bin/activate`
4. Install dependencies:
   `pip install -r requirements.txt`
5. Run unit tests (optional):
   `pytest`
6. Launch the visualizer:
   `python main.py`

## Controls

- **Left-Click / Drag:** Apply selected tool (Wall, Erase, Weight, Start, Goal).
- **Right-Click / Drag:** Quick erase.
- **Run / Pause:** Start or pause the search visualization.
- **Benchmark:** Run all 6 algorithms and generate `benchmark_results.png`.
- **Theme:** Switch between Studio color themes.

## Author

**Irfan Ali** — [mi3813465-dot](https://github.com/mi3813465-dot)