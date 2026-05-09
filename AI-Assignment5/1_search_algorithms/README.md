# Task 1: Search Algorithms

For this task I used Tic-Tac-Toe to test four search algorithms. Tic-Tac-Toe is simple, but it still works well for showing the difference between a full search and a faster search.

## Algorithms

### Minimax

Minimax checks every possible future move and assumes both players play correctly. It gives the best move, but it can be slow because it searches the whole tree.

### Alpha-Beta Pruning

Alpha-beta is basically minimax with shortcuts. It skips branches that cannot change the final answer. The result is the same as minimax, but it visits fewer nodes.

### Heuristic Alpha-Beta

This version stops after a certain depth and estimates the board instead of searching until the game ends. The heuristic gives points for open winning lines and gives more weight to two-in-a-row positions.

### Monte Carlo Tree Search

MCTS does not search everything. It plays many random games from the current position and uses the results to choose a move. More simulations usually means a better result.

## Files

| File | Purpose |
|------|---------|
| `game.py` | Tic-Tac-Toe board functions |
| `minimax.py` | Minimax algorithm |
| `alpha_beta.py` | Alpha-beta pruning |
| `heuristic_alpha_beta.py` | Depth-limited alpha-beta |
| `mcts.py` | Monte Carlo Tree Search |
| `run_tests.py` | Tests and benchmark output |

## Run

```bash
python run_tests.py
```
