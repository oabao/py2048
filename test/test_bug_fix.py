import unittest
import sys
import os

# Add the parent directory to the Python path to allow importing from 'controller'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from controller.FingerEvent import FingerEvent

class TestBugFix(unittest.TestCase):

    def setUp(self):
        """Set up a game board that is full and has no possible moves."""
        self.finger_event = FingerEvent()
        self.game_over_board = [
            [2, 4, 8, 16],
            [4, 2, 16, 8],
            [8, 16, 2, 4],
            [16, 8, 4, 2]
        ]
        self.not_game_over_board = [
            [2, 4, 8, 16],
            [4, 2, 16, 8],
            [8, 16, 2, 4],
            [16, 8, 4, 0] # one empty cell
        ]
        self.not_game_over_board_mergeable = [
            [2, 2, 8, 16],
            [4, 2, 16, 8],
            [8, 16, 2, 4],
            [16, 8, 4, 2]
        ]


    def test_game_over_condition(self):
        """Test that the game-over condition is correctly detected."""
        is_game_over = (
            self.game_over_board == self.finger_event.check_up(self.game_over_board) and
            self.game_over_board == self.finger_event.check_down(self.game_over_board) and
            self.game_over_board == self.finger_event.check_left(self.game_over_board) and
            self.game_over_board == self.finger_event.check_right(self.game_over_board)
        )
        self.assertTrue(is_game_over, "Game over should be detected when no moves are possible.")

    def test_not_game_over_condition_with_empty_cell(self):
        """Test that game is not over when there is an empty cell."""
        # This test is a bit tricky. The check methods don't add a new tile,
        # so if there's an empty cell, the board will change after a move.
        # However, the original finger* methods *would* add a tile, so we can't directly
        # use them for a pure "is a move possible" check.
        # The current game over logic is correct if there are empty cells, because a move is always possible.
        is_game_over = (
            self.not_game_over_board == self.finger_event.check_up(self.not_game_over_board) and
            self.not_game_over_board == self.finger_event.check_down(self.not_game_over_board) and
            self.not_game_over_board == self.finger_event.check_left(self.not_game_over_board) and
            self.not_game_over_board == self.finger_event.check_right(self.not_game_over_board)
        )
        self.assertFalse(is_game_over, "Game should not be over when there is an empty cell.")

    def test_not_game_over_condition_with_mergeable_cells(self):
        """Test that game is not over when there are mergeable cells."""
        is_game_over = (
            self.not_game_over_board_mergeable == self.finger_event.check_up(self.not_game_over_board_mergeable) and
            self.not_game_over_board_mergeable == self.finger_event.check_down(self.not_game_over_board_mergeable) and
            self.not_game_over_board_mergeable == self.finger_event.check_left(self.not_game_over_board_mergeable) and
            self.not_game_over_board_mergeable == self.finger_event.check_right(self.not_game_over_board_mergeable)
        )
        self.assertFalse(is_game_over, "Game should not be over when there are mergeable cells.")


if __name__ == '__main__':
    unittest.main()
