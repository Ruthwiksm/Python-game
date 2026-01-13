import tkinter as tk
from Startgame import StartGame

if __name__ == "__main__":
    root = tk.Tk()
    game = StartGame(root)
    root.mainloop()