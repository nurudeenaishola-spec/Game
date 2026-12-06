import unittest

import TicTacToe as ttt


class TestTicTacToe(unittest.TestCase):
    def test_new_board_and_draw(self):
        board = ttt.new_board()
        self.assertEqual(board, ["1", "2", "3", "4", "5", "6", "7", "8", "9"])
        self.assertFalse(ttt.is_draw(board))

        draw_board = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
        self.assertTrue(ttt.is_draw(draw_board))
        self.assertFalse(ttt.check_winner(draw_board, "X"))
        self.assertFalse(ttt.check_winner(draw_board, "O"))

    def test_all_eight_winning_lines(self):
        for line in ttt.WINNING_LINES:
            board = ttt.new_board()
            for idx in line:
                board[idx] = "X"
            self.assertTrue(ttt.check_winner(board, "X"), f"Failed to detect win on {line}")
            self.assertFalse(ttt.check_winner(board, "O"))

    def test_ai_takes_immediate_win_and_blocks_threat(self):
        # AI ('O') can win at index 2 (spots 1, 2 already O)
        win_board = ["O", "O", "3", "X", "X", "6", "7", "8", "9"]
        self.assertEqual(ttt.get_ai_move(win_board, difficulty="hard"), 2)

        # AI ('O') must block human ('X') from winning at index 8 (0, 4 are X)
        block_board = ["X", "2", "3", "4", "X", "6", "7", "8", "9"]
        # Actually index 8 completes diagonal (0, 4, 8)
        self.assertEqual(ttt.get_ai_move(block_board, difficulty="hard"), 8)

    def test_minimax_ai_never_loses_from_empty_board(self):
        # Exhaustively test all possible human ('X') paths against Hard AI ('O')
        def verify_ai_unbeatable(board, x_turn):
            if ttt.check_winner(board, "X"):
                self.fail(f"Human X defeated Hard AI on board: {board}")
            if ttt.check_winner(board, "O") or ttt.is_draw(board):
                return
            if x_turn:
                for idx in ttt.available_moves(board):
                    nxt = board[:]
                    nxt[idx] = "X"
                    verify_ai_unbeatable(nxt, False)
            else:
                ai_idx = ttt.get_ai_move(board, difficulty="hard")
                nxt = board[:]
                nxt[ai_idx] = "O"
                verify_ai_unbeatable(nxt, True)

        verify_ai_unbeatable(ttt.new_board(), True)


if __name__ == "__main__":
    unittest.main()
