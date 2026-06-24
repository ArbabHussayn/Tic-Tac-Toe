# Two Player Game AI

This project implements a simple two-player game, featuring both Tic-Tac-Toe and a simplified Connect-3 variant. The game includes AI agents that utilize the Mini-Max algorithm and Alpha-Beta pruning optimization to enhance gameplay.

## Project Structure

```
two_player_game_ai
├── src
│   ├── game
│   │   ├── __init__.py
│   │   ├── board.py
│   │   └── logic.py
│   ├── ai
│   │   ├── __init__.py
│   │   ├── minimax.py
│   │   └── alphabeta.py
│   ├── ui
│   │   ├── __init__.py
│   │   ├── terminal.py
│   │   └── gui.py
│   ├── metrics
│   │   ├── __init__.py
│   │   └── performance.py
│   └── main.py
├── requirements.txt
└── README.md
```

## Features

- **Two-Player Gameplay**: Play against another human or an AI opponent.
- **AI Options**: Choose between different AI implementations (Mini-Max and Alpha-Beta pruning).
- **User Interface**: Play through a terminal interface or a graphical user interface (GUI).
- **Performance Metrics**: Display metrics such as decision tree depth, number of nodes evaluated, and time taken for AI moves.

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd two_player_game_ai
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the game:
   ```
   python src/main.py
   ```

## Gameplay Rules

- Players take turns placing their marks (X or O) on the board.
- The first player to align three marks in a row (horizontally, vertically, or diagonally) wins the game.
- If the board is full and no player has won, the game ends in a draw.

## AI Implementations

- **Mini-Max Algorithm**: A decision-making algorithm that provides the optimal move for the AI by evaluating all possible moves.
- **Alpha-Beta Pruning**: An optimization technique for the Mini-Max algorithm that reduces the number of nodes evaluated in the decision tree.

## Performance Metrics

The game tracks and displays various performance metrics to evaluate the efficiency of the AI's decision-making process.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.