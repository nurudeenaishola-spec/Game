"""2-Player Terminal Tic-Tac-Toe Game.

Author: Nurudeen Ishola
"""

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


def new_board():
    """Creates a fresh board numbered 1 to 9."""
    return [str(i) for i in range(1, 10)]


def display_board(board):
    """Prints the current 3x3 board."""
    print()
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")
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


def ask_play_again():
    """Asks the players whether they want to play another round."""
    while True:
        answer = input("Play again? (Yes/No): ").strip().lower()
        if answer == "yes":
            return True
        if answer == "no":
            return False
        print("Invalid input. Please type Yes or No.")


def play_game():
    """Runs one full round of Tic-Tac-Toe."""
    board = new_board()
    players = ((1, "X"), (2, "O"))
    turn = 0

    display_board(board)

    while True:
        player_num, mark = players[turn % 2]
        move_idx = get_move(board, player_num, mark)
        board[move_idx] = mark
        display_board(board)

        if check_winner(board, mark):
            print(f"Player {player_num} ({mark}) wins!")
            return

        if is_draw(board):
            print("It's a draw!")
            return

        turn += 1


def main():
    """Starts the Tic-Tac-Toe program."""
    print("=== Tic-Tac-Toe ===")
    print("Player 1 is X | Player 2 is O")

    while True:
        play_game()
        if not ask_play_again():
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
