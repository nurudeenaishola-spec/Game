# Tic-Tac-Toe in Python

[![Python](https://img.shields.io/badge/Python-3.6+-blue?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A simple 2-player Tic-Tac-Toe game that runs in the terminal.

## Features

- 3x3 board numbered 1–9
- Player 1 is `X`, Player 2 is `O`
- Board updates after every move
- Detects a win (row, column, or diagonal) and a draw
- Rejects taken spots and invalid input without crashing
- Option to play again after each game

## Requirements

- Python 3.6 or higher

## How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/nurudeenaishola-spec/Game.git
   ```

2. Go into the folder:
   ```bash
   cd Game
   ```

3. Run the game:
   ```bash
   python3 TicTacToe.py
   ```

## How to Play

1. The board starts with numbers 1–9:
   ```text
    1 | 2 | 3
   ---+---+---
    4 | 5 | 6
   ---+---+---
    7 | 8 | 9
   ```
2. Players take turns typing a number (1–9) to place their mark.
3. The first player to get 3 in a row, column, or diagonal wins.
4. If the board fills up with no winner, the game is a draw.
5. After each game, type `Yes` to play again or `No` to quit.

## Error Handling

| Situation | Message |
|-----------|---------|
| Spot already taken | `Spot taken, try again` |
| Letter, symbol, or number outside 1–9 | `Invalid input. Please enter a number from 1 to 9.` |
| Play again answer isn't Yes/No | `Invalid input. Please type Yes or No.` |

## Project Structure

```text
Game/
├── TicTacToe.py
├── LICENSE
└── README.md
```

## Code Overview

| Function | Purpose |
|----------|---------|
| `new_board()` | Creates a fresh board |
| `display_board()` | Prints the board |
| `get_move()` | Gets and validates a player's move |
| `check_winner()` | Checks for a winning line |
| `is_draw()` | Checks if the board is full |
| `ask_play_again()` | Asks to replay |
| `play_game()` | Runs one round |
| `main()` | Starts the program |

## Author

Nurudeen Ishola
