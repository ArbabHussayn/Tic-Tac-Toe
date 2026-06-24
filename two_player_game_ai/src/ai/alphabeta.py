def alphabeta(board, depth, alpha, beta, maximizing_player):
    if board.is_terminal() or depth == 0:
        return board.evaluate()

    if maximizing_player:
        max_eval = float('-inf')
        for move in board.get_available_moves():
            board.place_move(move, 'X')  # Assuming 'X' is the maximizing player
            eval = alphabeta(board, depth - 1, alpha, beta, False)
            board.undo_move(move)
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        return max_eval
    else:
        min_eval = float('inf')
        for move in board.get_available_moves():
            board.place_move(move, 'O')  # Assuming 'O' is the minimizing player
            eval = alphabeta(board, depth - 1, alpha, beta, True)
            board.undo_move(move)
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break
        return min_eval

def best_move(board, depth):
    best_eval = float('-inf')
    move = None
    for possible_move in board.get_available_moves():
        board.place_move(possible_move, 'X')
        eval = alphabeta(board, depth - 1, float('-inf'), float('inf'), False)
        board.undo_move(possible_move)
        if eval > best_eval:
            best_eval = eval
            move = possible_move
    return move