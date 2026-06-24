class Board:
    def __init__(self, size=3):
        self.size = size
        self.board = [[' ' for _ in range(size)] for _ in range(size)]
    
    def reset(self):
        self.board = [[' ' for _ in range(self.size)] for _ in range(self.size)]
    
    def place_mark(self, row, col, mark):
        if self.board[row][col] == ' ':
            self.board[row][col] = mark
            return True
        return False
    
    def check_win(self, mark):
        # Check rows
        for row in self.board:
            if all(s == mark for s in row):
                return True
        
        # Check columns
        for col in range(self.size):
            if all(self.board[row][col] == mark for row in range(self.size)):
                return True
        
        # Check diagonals
        if all(self.board[i][i] == mark for i in range(self.size)):
            return True
        if all(self.board[i][self.size - 1 - i] == mark for i in range(self.size)):
            return True
        
        return False
    
    def is_full(self):
        return all(self.board[row][col] != ' ' for row in range(self.size) for col in range(self.size))
    
    def __str__(self):
        board_str = '\n'.join([' | '.join(row) for row in self.board])
        return board_str.replace(' ', '.')  # Replace empty spaces for better visibility in the terminal