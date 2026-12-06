"""Terminal Tic-Tac-Toe Game (2-Player Local & 1-Player vs Minimax AI).

Author: Nurudeen Ishola
"""

import random
import sys

WINNING_LINES = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)


def _format_cell(value):
    """Colorizes X and O marks when stdout is an interactive TTY."""
    if not sys.stdout.isatty():
        return value
    if value == "X":
        return "\033[96mX\033[0m"
    if value == "O":
        return "\033[95mO\033[0m"
    return f"\033[90m{value}\033[0m"


def new_board():
    """Creates a fresh board numbered 1 to 9."""
    return [str(i) for i in range(1, 10)]


def display_board(board):
    """Prints the current 3x3 board."""
    cells = [_format_cell(c) for c in board]
    print()
    print(f" {cells[0]} | {cells[1]} | {cells[2]}")
    print("---+---+---")
    print(f" {cells[3]} | {cells[4]} | {cells[5]}")
    print("---+---+---")
    print(f" {cells[6]} | {cells[7]} | {cells[8]}")
    print()


def get_move(board, player_num, mark):
    """Gets and validates a player's move (1-9)."""
    while True:
        raw = input(f"Player {player_num} ({mark}), choose a spot (1-9): ").strip()
        if not raw.isdigit():
            print("Invalid input. Please enter a number from 1 to 9.")
            continue

        choice = int(raw)
        if choice < 1 or choice > 9:
            print("Invalid input. Please enter a number from 1 to 9.")
            continue

        idx = choice - 1
        if board[idx] in ("X", "O"):
            print("Spot taken, try again")
            continue

        return idx


def check_winner(board, mark):
    """Checks whether the given mark has completed a winning line."""
    return any(all(board[i] == mark for i in line) for line in WINNING_LINES)


def is_draw(board):
    """Checks if all spots on the board have been filled."""
    return all(cell in ("X", "O") for cell in board)


def available_moves(board):
    """Returns indices of unoccupied board cells."""
    return [i for i, cell in enumerate(board) if cell not in ("X", "O")]


def minimax(board, is_maximizing, ai_mark="O", human_mark="X", depth=0):
    """Evaluates board positions recursively using Minimax with depth preference."""
    if check_winner(board, ai_mark):
        return 10 - depth
    if check_winner(board, human_mark):
        return depth - 10
    if is_draw(board):
        return 0

    if is_maximizing:
        best_score = -100
        for idx in available_moves(board):
            saved = board[idx]
            board[idx] = ai_mark
            score = minimax(board, False, ai_mark, human_mark, depth + 1)
            board[idx] = saved
            if score > best_score:
                best_score = score
        return best_score

    best_score = 100
    for idx in available_moves(board):
        saved = board[idx]
        board[idx] = human_mark
        score = minimax(board, True, ai_mark, human_mark, depth + 1)
        board[idx] = saved
        if score < best_score:
            best_score = score
    return best_score


def get_ai_move(board, difficulty="hard", ai_mark="O", human_mark="X"):
    """Selects the AI move using either random choice (easy) or Minimax (hard)."""
    moves = available_moves(board)
    if not moves:
        return None

    if difficulty == "easy":
        return random.choice(moves)

    if len(moves) == 9:
        return 4  # Center opening optimization

    best_score = -100
    best_move = moves[0]
    for idx in moves:
        saved = board[idx]
        board[idx] = ai_mark
        score = minimax(board, False, ai_mark, human_mark, depth=0)
        board[idx] = saved
        if score > best_score:
            best_score = score
            best_move = idx
    return best_move


def ask_play_again():
    """Asks the players whether they want to play another round."""
    while True:
        answer = input("Play again? (Yes/No): ").strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("Invalid input. Please type Yes or No.")


def select_game_mode():
    """Prompts user to choose 2-Player Local or 1-Player vs AI (Easy/Hard)."""
    while True:
        print("\nSelect Game Mode:")
        print("  1. 2-Player Local")
        print("  2. 1-Player vs AI")
        choice = input("Enter 1 or 2: ").strip()
        if choice == "1":
            return "pvp", None
        if choice == "2":
            while True:
                diff = input("Select AI difficulty (Easy / Hard): ").strip().lower()
                if diff in ("easy", "e"):
                    return "ai", "easy"
                if diff in ("hard", "h"):
                    return "ai", "hard"
                print("Invalid choice. Please type Easy or Hard.")
        print("Invalid input. Please enter 1 or 2.")


def play_game(mode="pvp", difficulty="hard", scoreboard=None):
    """Runs one full round of Tic-Tac-Toe and returns the winning mark or 'Draw'."""
    board = new_board()
    turn = 0
    display_board(board)

    while True:
        is_player_one = (turn % 2 == 0)
        player_num = 1 if is_player_one else 2
        mark = "X" if is_player_one else "O"

        if mode == "ai" and not is_player_one:
            move_idx = get_ai_move(board, difficulty=difficulty or "hard", ai_mark="O", human_mark="X")
            print(f"AI (O) chooses spot {move_idx + 1}.")
        else:
            move_idx = get_move(board, player_num, mark)

        board[move_idx] = mark
        display_board(board)

        if check_winner(board, mark):
            if mode == "ai" and mark == "O":
                print("AI (O) wins!")
            else:
                print(f"Player {player_num} ({mark}) wins!")
            if scoreboard is not None:
                scoreboard[mark] += 1
            return mark

        if is_draw(board):
            print("It's a draw!")
            if scoreboard is not None:
                scoreboard["Draws"] += 1
            return "Draw"

        turn += 1


def main():
    """Starts the Tic-Tac-Toe program."""
    try:
        print("=== Tic-Tac-Toe ===")
        mode, difficulty = select_game_mode()
        opponent = f"AI ({difficulty.title()})" if mode == "ai" else "Player 2"
        print(f"Player 1 is X | {opponent} is O")

        scoreboard = {"X": 0, "O": 0, "Draws": 0}

        while True:
            play_game(mode=mode, difficulty=difficulty, scoreboard=scoreboard)
            print(f"Scoreboard — X: {scoreboard['X']} | {opponent} (O): {scoreboard['O']} | Draws: {scoreboard['Draws']}")
            if not ask_play_again():
                print("Thanks for playing!")
                break
    except (KeyboardInterrupt, EOFError):
        print("\nGame exited. Thanks for playing!")


if __name__ == "__main__":
    main()
