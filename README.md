# Tic-Tac-Toe in Python

[![Python](https://img.shields.io/badge/Python-3.6+-blue?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A terminal Tic-Tac-Toe game supporting **2-Player Local** play as well as **1-Player vs AI** (powered by an unbeatable **Minimax** algorithm on Hard mode), complete with a multi-round scoreboard and crash-proof input validation.

## Features

- **2 Game Modes:** Play locally against a friend (`2-Player Local`) or challenge the AI (`Easy` or unbeatable `Hard` Minimax mode).
- **Multi-Round Scoreboard:** Tracks wins for `X`, `O`/AI, and `Draws` across replay rounds.
- **Terminal Polish:** Colorized `X` and `O` marks on interactive TTY terminals with graceful `Ctrl+C` exit handling.
- **Crash-Proof Validation:** Rejects non-numeric, out-of-range, and already-occupied moves cleanly.

## How to Run & Test

```bash
git clone https://github.com/nurudeenaishola-spec/Game.git
cd Game
python3 TicTacToe.py
```

Run the automated test suite (including an exhaustive proof that Hard Minimax AI never loses):

```bash
python3 -m unittest discover -s tests -v
```

## Project Structure

```text
Game/
├── TicTacToe.py            # Core game loop, validation & Minimax AI
├── tests/
│   └── test_tictactoe.py   # Unit tests & Minimax unbeaten verification
├── LICENSE                 # MIT License
└── README.md               # Project documentation
```

## Code Overview

| Function | Purpose |
|----------|---------|
| `new_board()` | Creates a fresh 1–9 board |
| `display_board()` | Prints the formatted 3x3 board |
| `get_move()` | Gets and validates a human player's move |
| `minimax()` / `get_ai_move()` | Computes optimal AI moves on Hard mode (or random on Easy) |
| `check_winner()` | Checks all 8 winning lines |
| `is_draw()` | Checks if the board is full |
| `ask_play_again()` | Accepts `Yes`/`No` (`y`/`n`) to replay |
| `play_game()` / `main()` | Orchestrates game modes, rounds, and scoreboard |

## Author

Nurudeen Ishola
