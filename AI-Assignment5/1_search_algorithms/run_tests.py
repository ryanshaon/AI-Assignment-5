# run_tests.py
# Simple tests and a small benchmark for the search algorithms.

import time

from game import create_board, print_board, X
import minimax as mm
import alpha_beta as ab
import heuristic_alpha_beta as hab
from mcts import mcts_search


def header(title):
    print("\n" + "=" * 55)
    print(f"  {title}")
    print("=" * 55)


def test_win_in_one():
    """X should win by playing the top-right square."""
    board = [
        ["X", "X", " "],
        ["O", " ", "O"],
        [" ", " ", " "],
    ]
    expected = (0, 2)

    header("Test 1: find the winning move")
    print_board(board)
    print(f"  Expected move: {expected}\n")

    passed = True
    for name, fn, kwargs in all_algorithms():
        move = fn(board, X, **kwargs)[0]
        ok = move == expected
        passed = passed and ok
        print(f"  [{'PASS' if ok else 'FAIL'}] {name:<24} chose {move}")

    return passed


def test_block_opponent():
    """O is about to win, so X should block it."""
    board = [
        ["X", " ", " "],
        ["O", "O", " "],
        [" ", " ", "X"],
    ]
    expected = (1, 2)

    header("Test 2: block the opponent")
    print_board(board)
    print(f"  Expected move: {expected}\n")

    passed = True
    for name, fn, kwargs in all_algorithms():
        move = fn(board, X, **kwargs)[0]
        is_mcts = "mcts" in name
        ok = move == expected
        if not is_mcts:
            passed = passed and ok
        label = "PASS" if ok else ("NOTE" if is_mcts else "FAIL")
        print(f"  [{label}] {name:<24} chose {move}")

    print("\n  Note: MCTS uses random rollouts, so it may miss this block sometimes.")
    return passed


def test_minimax_ab_agree():
    """Minimax and alpha-beta should always return the same score."""
    boards = [
        create_board(),
        [["X", " ", " "], [" ", "O", " "], [" ", " ", " "]],
        [["X", "O", "X"], [" ", "O", " "], [" ", " ", " "]],
        [["X", "O", "X"], ["O", "O", "X"], [" ", " ", " "]],
        [["X", "X", "O"], ["O", "O", "X"], ["X", " ", " "]],
    ]

    header("Test 3: minimax and alpha-beta agree")

    all_ok = True
    for i, board in enumerate(boards):
        _, score_mm, _ = mm.find_best_move(board, X)
        _, score_ab, _ = ab.find_best_move(board, X)
        ok = score_mm == score_ab
        all_ok = all_ok and ok
        print(f"  [{'PASS' if ok else 'FAIL'}] board {i}: minimax={score_mm}, alpha_beta={score_ab}")

    return all_ok


def benchmark():
    board = create_board()

    header("Benchmark: nodes from an empty board")
    print("  Fewer nodes means the algorithm did less work.\n")

    rows = []

    t0 = time.perf_counter()
    move_mm, _, n_mm = mm.find_best_move(board, X)
    t_mm = time.perf_counter() - t0
    rows.append(("Minimax", f"{n_mm:,}", f"{t_mm:.4f}s", str(move_mm)))

    t0 = time.perf_counter()
    move_ab, _, n_ab = ab.find_best_move(board, X)
    t_ab = time.perf_counter() - t0
    rows.append(("Alpha-Beta", f"{n_ab:,}", f"{t_ab:.4f}s", str(move_ab)))

    for depth in (3, 5):
        t0 = time.perf_counter()
        move_h, _, n_h = hab.find_best_move(board, X, max_depth=depth)
        t_h = time.perf_counter() - t0
        rows.append((f"Heuristic A-B d={depth}", f"{n_h:,}", f"{t_h:.4f}s", str(move_h)))

    for iters in (500, 2000):
        t0 = time.perf_counter()
        move_mc, _ = mcts_search(board, X, n_iterations=iters)
        t_mc = time.perf_counter() - t0
        rows.append((f"MCTS {iters} iters", "N/A", f"{t_mc:.4f}s", str(move_mc)))

    col_w = [max(len(r[i]) for r in rows + [("Algorithm", "Nodes", "Time", "Move")]) for i in range(4)]
    fmt = "  {:<{}} {:>{}}  {:>{}}  {}"
    print(fmt.format("Algorithm", col_w[0], "Nodes", col_w[1], "Time", col_w[2], "Move"))
    print("  " + "-" * (sum(col_w) + 6))
    for r in rows:
        print(fmt.format(r[0], col_w[0], r[1], col_w[1], r[2], col_w[2], r[3]))

    if n_mm > 0:
        pct = (1 - n_ab / n_mm) * 100
        print(f"\n  Alpha-beta explored {pct:.1f}% fewer nodes than minimax.")


def all_algorithms():
    return [
        ("minimax", mm.find_best_move, {}),
        ("alpha_beta", ab.find_best_move, {}),
        ("heuristic_ab d=6", hab.find_best_move, {"max_depth": 6}),
        ("mcts 3000 iters", mcts_adapter, {}),
    ]


def mcts_adapter(board, player, **_):
    move, _ = mcts_search(board, player, n_iterations=3000)
    return move, None, None


if __name__ == "__main__":
    print("\nAI Assignment 5 - Task 1: Search Algorithms")
    print("Game: Tic-Tac-Toe. X is the maximizing player.")

    results = [
        test_win_in_one(),
        test_block_opponent(),
        test_minimax_ab_agree(),
    ]

    benchmark()

    header("Summary")
    passed = sum(results)
    total = len(results)
    print(f"  Tests passed: {passed}/{total}")
    if passed == total:
        print("  All required tests passed.")
    else:
        print("  Some tests failed. Check the output above.")
    print()
