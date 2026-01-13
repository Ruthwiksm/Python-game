import random

#Creating a random function for the dice
class Dice:
    def roll(self):
        return random.randint(1, 6)