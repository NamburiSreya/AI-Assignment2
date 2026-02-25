Name: Rohitha Sreya Namburi
UTA ID: 1002223439

Programming Language: Python
Python Version:3.13.0
Library Used: sys

Code Overview:

This program implements a two-pile Red-Blue Nim game that can be played in Standard or Misere mode.
The computer uses the Minimax algorithm with Alpha-Beta pruning to make decisions.
A search depth can also be specified for extra credit, where a heuristic evaluation is used at the cutoff depth.

Function Descriptions:

1. check_end(state, mode)
Determines if the game has reached a terminal state (one of the piles is empty).
Returns the result based on the mode (standard or misere).

2. compute_score(player, state, version)
Calculates the player’s score based on remaining marbles.
In the standard version, a player loses points when a pile is empty.
In the misere version, a player gains points when a pile is empty.

3. generate_moves(state, version)
Generates all valid next states by removing 1 or 2 marbles from either pile.
The order of move generation depends on the game mode.
Standard mode order: remove 2 red, 2 blue, 1 red, 1 blue.
Misere mode order: reverse of standard.

4. heuristic_eval(player, state, version)
Used for depth-limited Minimax search.
Estimates the value of a state by averaging the scores of near-terminal outcomes (when red or blue pile is empty).

5. minimax_ab(version, turn, state, depth, alpha, beta)
Performs Minimax search with Alpha-Beta pruning.
The computer acts as the maximizing player, and the human acts as the minimizing player.
Returns the best score and the best move.

6. player_move(state, version, depth)
Handles the human player's turn.
Prompts the user to choose a pile (red or blue) and how many marbles to remove (1 or 2).
Updates the state and then calls the computer's turn.

7. computer_move(state, version, depth)
Determines the computer’s move using the Minimax algorithm with Alpha-Beta pruning.
Updates the state after choosing the best move and passes control to the human player.

8. main()
Reads command-line inputs and initializes the game.
Starts the game based on who moves first (computer or human).

Evaluation Function:

The evaluation function estimates potential terminal outcomes from the current game state.
It checks two possible near-end states: one where the red pile becomes empty and one where the blue pile becomes empty.
Each of these states is scored using compute_score() based on the mode (standard or misere) and the player.
The average of these scores is used as the heuristic value when the depth limit is reached.

How to Run the Program:

Basic Run (without depth limit):
python red_blue_nim.py <num-red> <num-blue> <version> <first-player>

Example:
python red_blue_nim.py 4 5 standard computer

Run with Depth Limit (Extra Credit):
python red_blue_nim.py <num-red> <num-blue> <version> <first-player> <depth>

Example:
python red_blue_nim.py 10 10 misere computer 3