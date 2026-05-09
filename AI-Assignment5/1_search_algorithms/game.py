# game.py
# Tic-Tac-Toe logic shared by all the search algorithms.
# Keeping it separate so each algorithm file stays clean.

import copy

X = 'X'
O = 'O'
EMPTY = ' '


def create_board():
    return [[EMPTY] * 3 for _ in range(3)]


def get_valid_moves(board):
    return [(r, c) for r in range(3) for c in range(3) if board[r][c] == EMPTY]


def make_move(board, row, col, player):
    new_board = copy.deepcopy(board)
    new_board[row][col] = player
    return new_board


def check_terminal(board):
    """Returns 'X', 'O', 'draw', or None (game still going)."""
    # rows
    for row in board:
        if row[0] == row[1] == row[2] != EMPTY:
            return row[0]
    # columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != EMPTY:
            return board[0][col]
    # diagonals
    if board[0][0] == board[1][1] == board[2][2] != EMPTY:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != EMPTY:
        return board[0][2]
    # draw if no moves left
    if not get_valid_moves(board):
        return 'draw'
    return None


def score_terminal(board):
    """Maps terminal state to +1 (X wins), -1 (O wins), 0 (draw), None (ongoing)."""
    result = check_terminal(board)
    if result == X:
        return 1
    if result == O:
        return -1
    if result == 'draw':
        return 0
    return None


def print_board(board):
    print()
    for i, row in enumerate(board):
        print(f"  {row[0]} | {row[1]} | {row[2]}")
        if i < 2:
            print("  --+---+--")
    print()
