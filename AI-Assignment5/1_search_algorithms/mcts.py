# mcts.py
# Monte Carlo Tree Search.
# This one uses random simulations instead of checking every branch.
#
# The four phases each iteration:
#   1. Selection
#   2. Expansion
#   3. Simulation
#   4. Backpropagation
#
# UCB1 balances moves that worked before with moves that still need testing.

import math
import random
import copy
from game import get_valid_moves, make_move, score_terminal, X, O


class MCTSNode:
    def __init__(self, board, player_just_moved, parent=None, move=None):
        self.board = board
        self.player_just_moved = player_just_moved  # who made the last move to reach this state
        self.next_player = O if player_just_moved == X else X
        self.parent = parent
        self.move = move        # the move that got us here
        self.children = []
        self.wins = 0.0
        self.visits = 0
        self.untried_moves = get_valid_moves(board)

    def is_terminal(self):
        return score_terminal(self.board) is not None

    def is_fully_expanded(self):
        return len(self.untried_moves) == 0

    def ucb1(self, c=math.sqrt(2)):
        if self.visits == 0:
            return float('inf')
        exploitation = self.wins / self.visits
        exploration = c * math.sqrt(math.log(self.parent.visits) / self.visits)
        return exploitation + exploration

    def best_child(self, c=math.sqrt(2)):
        return max(self.children, key=lambda child: child.ucb1(c))

    def expand(self):
        # pick a random untried move and add it as a new child
        move = self.untried_moves.pop(random.randrange(len(self.untried_moves)))
        r, c = move
        new_board = make_move(self.board, r, c, self.next_player)
        child = MCTSNode(new_board, self.next_player, parent=self, move=move)
        self.children.append(child)
        return child

    def simulate(self, original_player):
        """Randomly play out the game and return 1.0 (win), 0.0 (loss), 0.5 (draw)."""
        board = copy.deepcopy(self.board)
        current = self.next_player

        while score_terminal(board) is None:
            moves = get_valid_moves(board)
            if not moves:
                break
            r, c = random.choice(moves)
            board = make_move(board, r, c, current)
            current = O if current == X else X

        result = score_terminal(board)
        if result == 0:
            return 0.5
        if (result == 1 and original_player == X) or (result == -1 and original_player == O):
            return 1.0
        return 0.0

    def backpropagate(self, result):
        self.visits += 1
        self.wins += result
        if self.parent:
            # Flip the result because the parent is the other player.
            self.parent.backpropagate(1.0 - result)


def mcts_search(board, player, n_iterations=1000):
    """
    Run MCTS and return the best move for `player`.
    More iterations = better play, but slower.
    """
    # root represents the state BEFORE player makes their move.
    # Setting player_just_moved to opponent so root.next_player == player.
    opponent = O if player == X else X
    root = MCTSNode(board, opponent)

    for _ in range(n_iterations):
        node = root

        # 1. Selection
        while not node.is_terminal() and node.is_fully_expanded():
            node = node.best_child()

        # 2. Expansion
        if not node.is_terminal() and not node.is_fully_expanded():
            node = node.expand()

        # 3. Simulation
        result = node.simulate(player)

        # 4. Backpropagation
        node.backpropagate(result)

    # Pick the move that was explored the most.
    best = max(root.children, key=lambda c: c.visits)
    return best.move, root
