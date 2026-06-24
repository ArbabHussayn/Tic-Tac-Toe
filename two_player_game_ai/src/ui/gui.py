from tkinter import Tk, Frame, Button, messagebox
from game.board import Board
from ai.minimax import minimax
from ai.alphabeta import alphabeta

class TicTacToeGUI:
    def __init__(self, master):
        self.master = master
        self.master.title("Tic Tac Toe")
        self.board = Board()
        self.current_player = "X"
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        self.create_widgets()

    def create_widgets(self):
        frame = Frame(self.master)
        frame.pack()

        for row in range(3):
            for col in range(3):
                button = Button(frame, text="", font=('Arial', 24), width=5, height=2,
                                command=lambda r=row, c=col: self.on_button_click(r, c))
                button.grid(row=row, column=col)
                self.buttons[row][col] = button

    def on_button_click(self, row, col):
        if self.board.place_mark(row, col, self.current_player):
            self.buttons[row][col].config(text=self.current_player)
            if self.board.check_winner(self.current_player):
                messagebox.showinfo("Game Over", f"Player {self.current_player} wins!")
                self.reset_game()
            elif self.board.is_full():
                messagebox.showinfo("Game Over", "It's a draw!")
                self.reset_game()
            else:
                self.current_player = "O" if self.current_player == "X" else "X"
                self.ai_move()

    def ai_move(self):
        best_move = minimax(self.board)  # or alphabeta(self.board) for Alpha-Beta pruning
        if best_move:
            self.on_button_click(best_move[0], best_move[1])

    def reset_game(self):
        self.board.reset()
        self.current_player = "X"
        for row in range(3):
            for col in range(3):
                self.buttons[row][col].config(text="")

if __name__ == "__main__":
    root = Tk()
    game = TicTacToeGUI(root)
    root.mainloop()