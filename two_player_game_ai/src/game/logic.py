class GameLogic:
    def __init__(self, board):
        self.board = board
        self.current_player = 'X'

    def switch_player(self):
        self.current_player = 'O' if self.current_player == 'X' else 'X'

    def make_move(self, row, col):
        if self.board.is_empty(row, col):
            self.board.place_mark(row, col, self.current_player)
            if self.check_win(self.current_player):
                return f'Player {self.current_player} wins!'
            self.switch_player()
            return 'Next turn'
        return 'Invalid move'

    def check_win(self, player):
        # Check rows, columns, and diagonals for a win
        return (self.check_rows(player) or
                self.check_columns(player) or
                self.check_diagonals(player))

    def check_rows(self, player):
        for row in self.board.grid:
            if all(cell == player for cell in row):
                return True
        return False

    def check_columns(self, player):
        for col in range(self.board.size):
            if all(self.board.grid[row][col] == player for row in range(self.board.size)):
                return True
        return False

    def check_diagonals(self, player):
        return (all(self.board.grid[i][i] == player for i in range(self.board.size)) or
                all(self.board.grid[i][self.board.size - 1 - i] == player for i in range(self.board.size)))

    def reset_game(self):
        self.board.reset() 
        self.current_player = 'X'