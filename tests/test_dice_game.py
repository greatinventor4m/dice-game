import unittest

from src.dice_game import roll_dice


class TestDiceGame(unittest.TestCase):

    def test_roll_dice_returns_1_6(self):
        for i in range(100):
            self.assertGreaterEqual(roll_dice(), 1)
            self.assertLessEqual(roll_dice(), 6)

if __name__ == "__main__":
    unittest.main()