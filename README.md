# Pacman Multi-Agent Routing Constraint Solver

An implementation of fundamental artificial intelligence search frameworks designed to navigate complex, deterministic grid environments. This repository showcases decoupled graph-search algorithms and heuristic optimization models engineered to solve multi-point routing constraints efficiently.

---

## 🛠️ Core Engineering Highlights

- **Optimized State-Space Formulation:** Expanded traditional 2D coordinate routing into higher-dimensional state representations `((x, y), (visitation_flags))` to solve history-dependent pathing constraints without combinatorial explosion.
- **Mathematical Heuristic Design:** Devised admissible and consistent heuristic relaxation architectures utilizing L1 Norm metrics and true graph distance metrics to guarantee shortest-path bounds.
- **Resource Footprint Control:** Controlled algorithm time and space complexities using $O(1)$ hash-set memoization layers to prune redundant frontier expansions and eliminate infinite cyclic loops.

---

## 📐 Algorithmic Architecture

The core solver mechanics are split into two decoupled layers: generic graph-search engines (`search.py`) and specialized domain state problem formulations (`searchAgents.py`).

### 1. Uninformed Search Implementations (`search.py`)
- **Depth-First Search (DFS):** Explores deep state branches first using an explicit Last-In, First-Out (LIFO) stack constraint. Bounded by an expanded hash-set layer to handle graph traversal safely.
- **Breadth-First Search (BFS):** Guarantees step-count optimality in unweighted environments by executing level-order traversal using a First-In, First-Out (FIFO) queue.
- **Uniform Cost Search (UCS):** Explores weighted graphs by prioritizing the path of least cumulative cost ($g(n)$) via a min-heap Priority Queue. Protects cost-optimality by enforcing terminal goal-testing at the node expansion (pop) phase rather than the generation (push) phase.

### 2. Informed Heuristic Search (`search.py` + `searchAgents.py`)
- **A\* Search:** Minimizes path cost metrics by tracking the evaluation function:
  $$f(n) = g(n) + h(n)$$
  where $g(n)$ is the historical backward cost to reach the node, and $h(n)$ is the forward heuristic estimation to the target.

### 3. High-Dimensional Search Problems (`searchAgents.py`)
- **The Corners Problem:** Formulates a compound state tracker to visit all four corners of an arbitrary maze map layout. Implements an admissible, consistent `corners_heuristic` that dynamically calculates the maximum remaining Manhattan distance to unvisited targets, ensuring:
  $$h(n) \le h^*(n)$$
- **The Food Search Problem:** Resolves complete grid-clearing objectives by calling a localized path solver (`maze_distance`) to determine true graph distance metrics around complex wall boundaries, providing an ultra-tight lower bound for complex maze constraints.

---

## 🚀 Performance Metrics & Verification

To verify the mathematical validity and efficiency of the graph search engines, the solutions were stress-tested against standard benchmark layouts.

### Uninformed Graph Traversal Benchmarks
Executed on `mediumMaze` to compare frontier exploration overhead:

```bash
# Test Execution Commands
python pacman.py -l mediumMaze -p SearchAgent -a fn=dfs
python pacman.py -l mediumMaze -p SearchAgent -a fn=bfs
python pacman.py -l mediumMaze -p SearchAgent -a fn=ucs