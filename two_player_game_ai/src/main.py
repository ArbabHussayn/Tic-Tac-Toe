# This file serves as the entry point for the application, setting up the game, handling user input for AI choice, and launching the appropriate UI.

from game.board import Board
from game.logic import GameLogic
from ai.minimax import minimax
from ai.alphabeta import alphabeta
from ui.terminal import TerminalUI
from ui.gui import GUI
from metrics.performance import PerformanceMetrics

def main():
    print("Welcome to the Two-Player Game!")
    game_mode = input("Choose game mode (1: Terminal, 2: GUI): ")

    board = Board()
    logic = GameLogic(board)
    performance_metrics = PerformanceMetrics()

    if game_mode == '1':
        ui = TerminalUI(logic, performance_metrics)
    elif game_mode == '2':
        ui = GUI(logic, performance_metrics)
    else:
        print("Invalid choice. Exiting.")
        return

    ai_choice = input("Choose AI version (1: Mini-Max, 2: Alpha-Beta): ")
    if ai_choice == '1':
        logic.set_ai_algorithm(minimax)
    elif ai_choice == '2':
        logic.set_ai_algorithm(alphabeta)
    else:
        print("Invalid AI choice. Exiting.")
        return

    ui.start_game()

if __name__ == "__main__":
    main()