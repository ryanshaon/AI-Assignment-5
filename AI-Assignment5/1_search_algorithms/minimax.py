# minimax.py
# Plain minimax. It checks the whole game tree and finds the best move.
# X is the maximising player (+1), O is the minimising player (-1).
#
# There is no pruning in this file, so it is the slowest version.

from game import get_valid_moves, make_move, score_terminal, X, O

# Counter used for the benchmark.
_nodes_visited = 0


def minimax(board, is_maximizing):
    global _nodes_visited
    _nodes_visited += 1

    score = score_terminal(board)
    if score is not None:
        return score

    moves = get_valid_moves(board)

    if is_maximizing:
        best = float('-inf')
        for r, c in moves:
            child = make_move(board, r, c, X)
            val = minimax(child, False)
            if val > best:
                best = val
        return best
    else:
        best = float('inf')
        for r, c in moves:
            child = make_move(board, r, c, O)
            val = minimax(child, True)
            if val < best:
                best = val
        return best


def find_best_move(board, player):
    """Returns (best_move, score, nodes_visited)."""
    global _nodes_visited
    _nodes_visited = 0

    is_maximizing = (player == X)
    best_score = float('-inf') if is_maximizing else float('inf')
    best_move = None

    for r, c in get_valid_moves(board):
        child = make_move(board, r, c, player)
        score = minimax(child, not is_maximizing)

        if is_maximizing and score > best_score:
            best_score = score
            best_move = (r, c)
        elif not is_maximizing and score < best_score:
            best_score = score
            best_move = (r, c)

    return best_move, best_score, _nodes_visited
