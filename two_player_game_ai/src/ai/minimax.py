def minimax(board, depth, is_maximizing):
    if board.check_winner() == 'X':
        return -1
    elif board.check_winner() == 'O':
        return 1
    elif board.is_full():
        return 0

    if is_maximizing:
        best_score = float('-inf')
        for move in board.available_moves():
            board.place_mark(move, 'O')
            score = minimax(board, depth + 1, False)
            board.remove_mark(move)
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for move in board.available_moves():
            board.place_mark(move, 'X')
            score = minimax(board, depth + 1, True)
            board.remove_mark(move)
            best_score = min(score, best_score)
        return best_score

def best_move(board):
    best_score = float('-inf')
    move = None
    for possible_move in board.available_moves():
        board.place_mark(possible_move, 'O')
        score = minimax(board, 0, False)
        board.remove_mark(possible_move)
        if score > best_score:
            best_score = score
            move = possible_move
    return move