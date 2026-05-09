# alpha_beta.py
# Minimax with Alpha-Beta pruning.
# It gives the same result as minimax, but skips branches that cannot
# affect the final decision.
#
# alpha = best score the maximiser has guaranteed so far on this path
# beta  = best score the minimiser has guaranteed so far on this path
# If beta <= alpha, we can stop checking that branch.

from game import get_valid_moves, make_move, score_terminal, X, O

_nodes_visited = 0


def alpha_beta(board, alpha, beta, is_maximizing):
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
            val = alpha_beta(child, alpha, beta, False)
            if val > best:
                best = val
            if best > alpha:
                alpha = best
            if beta <= alpha:
                break  # beta cutoff
        return best
    else:
        best = float('inf')
        for r, c in moves:
            child = make_move(board, r, c, O)
            val = alpha_beta(child, alpha, beta, True)
            if val < best:
                best = val
            if best < beta:
                beta = best
            if beta <= alpha:
                break  # alpha cutoff
        return best


def find_best_move(board, player):
    """Returns (best_move, score, nodes_visited)."""
    global _nodes_visited
    _nodes_visited = 0

    is_maximizing = (player == X)
    best_score = float('-inf') if is_maximizing else float('inf')
    best_move = None
    alpha = float('-inf')
    beta = float('inf')

    for r, c in get_valid_moves(board):
        child = make_move(board, r, c, player)
        score = alpha_beta(child, alpha, beta, not is_maximizing)

        if is_maximizing and score > best_score:
            best_score = score
            best_move = (r, c)
            alpha = max(alpha, best_score)
        elif not is_maximizing and score < best_score:
            best_score = score
            best_move = (r, c)
            beta = min(beta, best_score)

    return best_move, best_score, _nodes_visited
