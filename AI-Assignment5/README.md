# AI Assignment 5

This is my submission for AI Assignment 5. I kept each part in a separate folder so it is easier to run and check.

## Folders

| Folder | Topic |
|--------|-------|
| `1_search_algorithms/` | Minimax, alpha-beta pruning, heuristic alpha-beta, and MCTS |
| `2_travel_planner/` | Simple AI travel planner using small knowledge bases |
| `3_knowledge_graphs/` | Knowledge graph example using NetworkX |
| `4_bayesian_networks/` | Bayesian network inference from scratch |

## Setup

```bash
pip install -r requirements.txt
```

I used Python 3.9+, so that version or newer should work.

## Running the programs

```bash
cd 1_search_algorithms
python run_tests.py
```

```bash
cd 2_travel_planner
python demo.py
```

```bash
cd 3_knowledge_graphs
python demo.py
```

```bash
cd 4_bayesian_networks
python demo.py
```

## Short description

Task 1 compares different search algorithms on Tic-Tac-Toe. Task 2 makes travel plans from destination, food, and wine data. Task 3 builds a small travel knowledge graph and runs queries on it. Task 4 uses a Bayesian network to update illness probabilities when symptoms are given.
