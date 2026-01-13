class Player:
    #Contains the player details and stats
    def __init__(self, name, color):
        self.name = name
        self.color = color
        self.position = 0
        self.moves_log = []
        self.snakebites = 0
        self.ladders_climbed = 0