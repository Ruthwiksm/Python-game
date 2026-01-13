import tkinter as tk
from Dice import Dice
from Board import Board
from tkinter import messagebox
from Snakes import Snakes
from Ladders import Ladders
from Player import Player
from Display_results import DisplayResults

class StartGame:
    #creating the colours for players, along with the dice, snakes and ladders
    def __init__(self, root):
        self.players = []
        self.player_colors = ["red", "blue", "green", "pink", "purple", "orange"]
        self.dice = Dice()
        self.snakes = Snakes().snakes
        self.ladders = Ladders().ladders
        self.root = root
        self.create_widgets()

    #Creating widgets and buttons for the game
    def create_widgets(self):
        self.root.title("Snakes and Ladders")
        self.root.geometry("1000x800")

        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(expand=True, fill=tk.BOTH)

        self.board_canvas = tk.Canvas(self.main_frame, width=600, height=600, bg="white", highlightthickness=2, highlightbackground="black")
        self.board_canvas.pack(side=tk.LEFT, padx=20, pady=20)

        # Add legend beside the board
        self.legend_frame = tk.Frame(self.main_frame)
        self.legend_frame.pack(side=tk.LEFT, padx=10, pady=10)

        self.snake_legend = tk.Label(self.legend_frame, text="Snake", fg="red")
        self.snake_legend.pack()

        self.ladder_legend = tk.Label(self.legend_frame, text="Ladder", fg="green")
        self.ladder_legend.pack()

        self.player_name_label = tk.Label(self.main_frame, text="Enter the player names in order of chance(no more than 6):")
        self.player_name_label.pack()

        self.player_name_entry = tk.Entry(self.main_frame)
        self.player_name_entry.pack()

        self.add_player_button = tk.Button(self.main_frame, text="Add Player", command=self.add_player)
        self.add_player_button.pack()

        self.start_button = tk.Button(self.main_frame, text="Start Game", command=self.start_game)
        self.start_button.pack()

        self.dice_button = tk.Button(self.main_frame, text="Roll Dice", command=self.roll_dice)
        self.dice_button.pack()
        self.dice_button.config(state='disabled')

        self.dice_result_label = tk.Label(self.main_frame, text="")
        self.dice_result_label.pack()

        self.current_player_label = tk.Label(self.main_frame, text="")
        self.current_player_label.pack()

        self.moves_text = tk.Text(self.main_frame, state='disabled', width=50, height=10)
        self.moves_text.pack()

        self.player_names_frame = tk.Frame(self.main_frame)
        self.player_names_frame.pack(side=tk.BOTTOM, padx=10, pady=10)

        self.draw_board()
    
    #Creating the board

    def draw_board(self):
        self.board_canvas.delete("all")
        colors = ["#FFCCCC", "#FFCC99", "#FFFF99", "#CCFFCC", "#CCFFFF", "#CCCCFF", "#FFCCFF", "#FF99CC", "#FF9966", "#FFFF66"]
        for i in range(10):
            for j in range(10):
                x1 = j * 60
                y1 = i * 60
                x2 = x1 + 60
                y2 = y1 + 60
                color = colors[(i + j) % len(colors)]
                self.board_canvas.create_rectangle(x1, y1, x2, y2, fill=color)
                if i % 2 == 0:
                    number = 100 - (i * 10 + j)
                else:
                    number = 100 - (i * 10 + (9 - j))
                self.board_canvas.create_text(x1 + 30, y1 + 30, text=str(number), font=("Helvetica", 12, "bold"))

        for start, end in self.snakes.items():
            self.draw_snake(start, end)

        for start, end in self.ladders.items():
            self.draw_ladder(start, end)

#Drawing the snakes and ladders

    def draw_snake(self, start, end):
        start_x, start_y = self.get_coordinates(start)
        end_x, end_y = self.get_coordinates(end)
        self.draw_zigzag(start_x, start_y, end_x, end_y, "red")

    def draw_ladder(self, start, end):
        start_x, start_y = self.get_coordinates(start)
        end_x, end_y = self.get_coordinates(end)
        self.board_canvas.create_line(start_x, start_y, end_x, end_y, fill="green", width=2)
        self.board_canvas.create_line(start_x + 10, start_y, end_x + 10, end_y, fill="green", width=2)
        
        # Add small lines to join the double lines
        step = 10
        dx = (end_x - start_x) / step
        dy = (end_y - start_y) / step
        for i in range(step + 1):
            x = start_x + i * dx
            y = start_y + i * dy
            self.board_canvas.create_line(x, y, x + 10, y, fill="green", width=1)
    
    #Zigzagging the snakes to make it look like a snake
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
            self.board_canvas.create_line(points[i][0], points[i][1], points[i + 1][0], points[i + 1][1], fill=color, width=4)

    def get_coordinates(self, position):
        row = (100 - position) // 10
        col = (100 - position) % 10
        if row % 2 == 0:
            x = col * 60 + 30
        else:
            x = (9 - col) * 60 + 30
        y = row * 60 + 30
        return x, y

    def add_player(self):
        player_name = self.player_name_entry.get()
        
        # Check if the player name contains any digits
        if any(char.isdigit() for char in player_name):
            messagebox.showerror("Error", "Incorrect: Enter a proper name without numbers.")
            return
        
        # Check if the player name is already taken
        if player_name in [player.name for player in self.players]:
            messagebox.showerror("Error", "Similar name error: This name is already taken.")
            return
        
        if len(self.players) < 6 and player_name:
            color = self.player_colors[len(self.players) % len(self.player_colors)]
            self.players.append(Player(player_name, color))
            self.player_name_entry.delete(0, tk.END)
            self.update_player_names()
        else:
            messagebox.showerror("Error", "Maximum number of players is 6.")

    def update_player_names(self):
        for widget in self.player_names_frame.winfo_children():
            widget.destroy()
        for player in self.players:
            label = tk.Label(self.player_names_frame, text=player.name, bg=player.color, width=20)
            label.pack(pady=2)

    def start_game(self):

        #no players added
        if not self.players:
            messagebox.showerror("Error", "Please add at least one player.")
            return

        self.update_board()
        self.dice_button.config(state='normal')
        self.current_player_index = 0
        self.play_turn()

    #The turn of the player
    def roll_dice(self):
        current_player = self.players[self.current_player_index]
        self.current_player_label.config(text=f"{current_player.name} rolled the dice. Next player's turn.")
        dice_value = self.dice.roll()
        self.dice_result_label.config(text=f"Dice rolled: {dice_value}")
        self.move_player(current_player, dice_value)

    #moving the player according to the dice and board
    def move_player(self, player, dice_value):
        new_position = player.position + dice_value
        self.log_move(f"{player.name} rolled a {dice_value}")

        if new_position > 100:
            self.log_move(f"{player.name} stays at {player.position}")
        else:
            player.position = new_position
            if new_position in self.snakes:
                player.position = self.snakes[new_position]
                player.snakebites += 1
                self.log_move(f"{player.name} got snakebitten to {player.position}")
            elif new_position in self.ladders:
                player.position = self.ladders[new_position]
                player.ladders_climbed += 1
                self.log_move(f"{player.name} laddered up to {player.position}")
            else:
                self.log_move(f"{player.name} moved to {player.position}")
            player.moves_log.append(player.position)
        self.update_board()
        self.check_winner(player)

    #Finding and declaring the winner
    def check_winner(self, player):
        if player.position == 100:
            self.log_move(f"{player.name} wins the game!")
            display_results = DisplayResults(self.players)
            display_results.display_final_stats()
            self.dice_button.config(state='disabled')

            # Add Play Again and Exit options
            play_again = messagebox.askyesno("Game Over", f"{player.name} wins the game! Do you want to play again?")
            if play_again:
                self.reset_game()
            else:
                self.root.quit()
        else:
            self.current_player_index = (self.current_player_index + 1) % len(self.players)

    def reset_game(self):
        self.players = []
        self.dice_button.config(state='disabled')
        self.dice_result_label.config(text="")
        self.current_player_label.config(text="")
        self.moves_text.config(state='normal')
        self.moves_text.delete(1.0, tk.END)
        self.moves_text.config(state='disabled')
        self.update_player_names()
        self.update_board()

    def log_move(self, message):
        self.moves_text.config(state='normal')
        self.moves_text.insert(tk.END, message + "\n")
        self.moves_text.config(state='disabled')

    def update_board(self):
        self.draw_board()
        for player in self.players:
            x, y = self.get_coordinates(player.position)
            self.board_canvas.create_oval(x-10, y-10, x+10, y+10, fill=player.color)
            self.board_canvas.create_text(x, y, text=player.name[0], fill="white")