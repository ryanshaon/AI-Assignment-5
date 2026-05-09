# heuristic_alpha_beta.py
# Alpha-beta with a depth limit and a simple heuristic.
#
# The idea is to stop after max_depth and estimate the board from there.
#
# The heuristic counts open rows, columns, and diagonals.

from game import get_valid_moves, make_move, score_terminal, X, O, EMPTY

_nodes_visited = 0

# all 8 possible winning lines (as coordinate lists)
LINES = [
    [(0, 0), (0, 1), (0, 2)],
    [(1, 0), (1, 1), (1, 2)],
    [(2, 0), (2, 1), (2, 2)],
    [(0, 0), (1, 0), (2, 0)],
    [(0, 1), (1, 1), (2, 1)],
    [(0, 2), (1, 2), (2, 2)],
    [(0, 0), (1, 1), (2, 2)],
    [(0, 2), (1, 1), (2, 0)],
]


def heuristic(board):
    """Estimate board value without searching deeper."""
    terminal = score_terminal(board)
    if terminal is not None:
        return terminal * 100  # real wins/losses matter most

    score = 0
    for line in LINES:
        cells = [board[r][c] for r, c in line]
        x_count = cells.count(X)
        o_count = cells.count(O)

        # Only count lines that the other player has not blocked.
        if o_count == 0 and x_count > 0:
            score += x_count ** 2
        if x_count == 0 and o_count > 0:
            score -= o_count ** 2

    return score


def h_alpha_beta(board, depth, max_depth, alpha, beta, is_maximizing):
    global _nodes_visited
    _nodes_visited += 1

    terminal = score_terminal(board)
    if terminal is not None:
        return terminal * 100

    if depth >= max_depth:
        return heuristic(board)

    moves = get_valid_moves(board)

    if is_maximizing:
        best = float('-inf')
        for r, c in moves:
            child = make_move(board, r, c, X)
            val = h_alpha_beta(child, depth + 1, max_depth, alpha, beta, False)
            if val > best:
                best = val
            alpha = max(alpha, best)
            if beta <= alpha:
                break
        return best
    else:
        best = float('inf')
        for r, c in moves:
            child = make_move(board, r, c, O)
            val = h_alpha_beta(child, depth + 1, max_depth, alpha, beta, True)
            if val < best:
                best = val
            beta = min(beta, best)
            if beta <= alpha:
                break
        return best


def find_best_move(board, player, max_depth=4):
    """Returns (best_move, score, nodes_visited). max_depth controls the search horizon."""
    global _nodes_visited
    _nodes_visited = 0

    is_maximizing = (player == X)
    best_score = float('-inf') if is_maximizing else float('inf')
    best_move = None
    alpha = float('-inf')
    beta = float('inf')

    for r, c in get_valid_moves(board):
        child = make_move(board, r, c, player)
        score = h_alpha_beta(child, 1, max_depth, alpha, beta, not is_maximizing)

        if is_maximizing and score > best_score:
            best_score = score
            best_move = (r, c)
            alpha = max(alpha, best_score)
        elif not is_maximizing and score < best_score:
            best_score = score
            best_move = (r, c)
            beta = min(beta, best_score)

    return best_move, best_score, _nodes_visited
