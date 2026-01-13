import unittest
from Dice import Dice

class TestDice(unittest.TestCase):
    def setUp(self):
        # Initialize the Dice instance
        self.dice = Dice()

    def test_dice_roll_range(self):
        # Test if the dice roll generates values between 1 and 6
        for _ in range(100):  # Test multiple rolls to ensure randomness
            roll = self.dice.roll()
            self.assertGreaterEqual(roll, 1, "Dice roll should be at least 1")
            self.assertLessEqual(roll, 6, "Dice roll should be at most 6")

    def test_dice_roll_randomness(self):
        # Test if the dice roll generates different values (basic randomness check)
        rolls = [self.dice.roll() for _ in range(100)]
        self.assertGreater(len(set(rolls)), 1, "Dice rolls should generate more than one unique value")

if __name__ == '__main__':
    unittest.main()