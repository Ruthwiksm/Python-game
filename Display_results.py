import tkinter as tk
from tkinter import messagebox
class DisplayResults:
    def __init__(self, players):
        self.players = players
    #Showing all the statistics for the game for each player
    def display_final_stats(self):
        final_stats = "Final Statistics:\n"
        for player in self.players:
            final_stats += f"{player.name}:\n"
            final_stats += f"  Moves: {len(player.moves_log)}\n"
            final_stats += f"  Snakebites: {player.snakebites}\n"
            final_stats += f"  Ladders Climbed: {player.ladders_climbed}\n"
            final_stats += f"  Final Position: {player.position}\n"
        messagebox.showinfo("Game Over", final_stats)
