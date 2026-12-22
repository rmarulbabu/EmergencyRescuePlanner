# Emergency Rescue Route Planner

An AI practical project that models an emergency rescue robot travelling from an entrance to a patient's location through a directed graph, and compares three classic search strategies for finding the route.

## Objective

Find a route from location `A` (entrance) to location `L` (patient) using:

- **Breadth-First Search (BFS):** finds a path with the fewest edges.
- **Uniform-Cost Search (UCS):** finds the least-cost path using the defined travel costs.
- **Iterative Deepening Search (IDS):** repeatedly performs depth-limited search until it finds the goal.

## Environment

| Location | Meaning |
| --- | --- |
| `A` | Entrance |
| `B` through `K` | Intermediate locations |
| `L` | Patient location |

The directed graph is:

```text
A -> B, C
B -> D, E
C -> F, G
D -> H
E -> H
F -> I
G -> J
H -> K
I -> K
J -> K
K -> L
```

Travel costs for each edge are defined in `rescue_route.py` and are used by UCS.

## Requirements

- Python 3.8 or newer
- No third-party packages

## Run

```bash
python rescue_route.py
```

This prints the BFS path, the UCS path with its minimum cost, and the IDS path.

## Expected Output

```text
BFS Path: ['A', 'B', 'D', 'H', 'K', 'L']
UCS Path: ['A', 'B', 'E', 'H', 'K', 'L']
Minimum Cost: 8
IDS Path: ['A', 'B', 'D', 'H', 'K', 'L']
```

## Tests

```bash
python -m unittest
```

## Project Files

- `rescue_route.py` — graph, travel costs, and the BFS, UCS, and IDS implementations.
- `test_rescue_route.py` — unit tests for BFS, UCS, IDS, and unreachable goals.
- `README.md` — project documentation.

## Author

**Arul Babu** — Computer Science Engineering student, Coimbatore, Tamil Nadu, India.

- GitHub: [github.com/rmarulbabu](https://github.com/rmarulbabu)
- Portfolio: [codebyarul.onrender.com](https://codebyarul.onrender.com/)
