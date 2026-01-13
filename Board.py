class Board:
    def __init__(self, canvas, snakes, ladders, player_positions=None):
        self.canvas = canvas
        self.snakes = snakes
        self.ladders = ladders
        self.player_positions = player_positions if player_positions else {}

    def draw_board(self):
        self.canvas.delete("all")
        for i in range(10):
            for j in range(10):
                x1 = j * 50
                y1 = i * 50
                x2 = x1 + 50
                y2 = y1 + 50
                self.canvas.create_rectangle(x1, y1, x2, y2, fill="white")
                if i % 2 == 0:
                    number = 100 - (i * 10 + j)
                else:
                    number = 100 - (i * 10 + (9 - j))
                self.canvas.create_text(x1 + 25, y1 + 25, text=str(number))

        for start, end in self.snakes.items():
            self.draw_snake(start, end)

        for start, end in self.ladders.items():
            self.draw_ladder(start, end)

        self.draw_players()

    def draw_snake(self, start, end):
        start_x, start_y = self.get_coordinates(start)
        end_x, end_y = self.get_coordinates(end)
        self.draw_zigzag(start_x, start_y, end_x, end_y, "red")

    def draw_ladder(self, start, end):
        start_x, start_y = self.get_coordinates(start)
        end_x, end_y = self.get_coordinates(end)
        self.canvas.create_line(start_x, start_y, end_x, end_y, fill="green", width=2)
        self.canvas.create_line(start_x + 5, start_y, end_x + 5, end_y, fill="green", width=2)

    def draw_zigzag(self, x1, y1, x2, y2, color):
        step = 10
        points = []
        dx = (x2 - x1) / step
        dy = (y2 - y1) / step
        for i in range(step + 1):
            if i % 2 == 0:
                points.append((x1 + i * dx, y1 + i * dy))
            else:
                points.append((x1 + i * dx, y1 + i * dy + 10))
        for i in range(len(points) - 1):
            self.canvas.create_line(points[i][0], points[i][1], points[i + 1][0], points[i + 1][1], fill=color, width=2)

    def get_coordinates(self, position):
        row = (100 - position) // 10
        col = (100 - position) % 10
        if row % 2 == 0:
            x = col * 50 + 25
        else:
            x = (9 - col) * 50 + 25
        y = row * 50 + 25
        return x, y

    def draw_players(self):
        for player, position in self.player_positions.items():
            x, y = self.get_coordinates(position)
            self.canvas.create_oval(x - 10, y - 10, x + 10, y + 10, fill="blue")
            self.canvas.create_text(x, y, text=player, fill="white")