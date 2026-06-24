class TerminalUI:
    def __init__(self, game_logic, ai_player):
        self.game_logic = game_logic
        self.ai_player = ai_player

    def display_board(self):
        board = self.game_logic.get_board()
        for row in board:
            print(" | ".join(row))
            print("-" * 9)

    def get_player_input(self):
        while True:
            try:
                move = int(input("Enter your move (1-9): ")) - 1
                if self.game_logic.is_valid_move(move):
                    return move
                else:
                    print("Invalid move. Try again.")
            except ValueError:
                print("Please enter a number between 1 and 9.")

    def play(self):
        while not self.game_logic.is_game_over():
            self.display_board()
            if self.game_logic.current_player == 'X':
                move = self.get_player_input()
            else:
                move = self.ai_player.get_move(self.game_logic.get_board())
                print(f"AI chose move: {move + 1}")

            self.game_logic.make_move(move)
        
        self.display_board()
        if self.game_logic.get_winner():
            print(f"Player {self.game_logic.get_winner()} wins!")
        else:
            print("It's a draw!")