import sys

# -----------------------------


# Check if the current game state is terminal (win/loss)
# -----------------------------
def check_end(state, mode):
    # Game ends when either pile is empty
    if state[0] == 0 or state[1] == 0:
        return 1 if mode == "misere" else -1
    return 0


# -----------------------------
# Compute score based on remaining marbles and player type
# -----------------------------
def compute_score(player, state, version):
    total = (state[0] * 2) + (state[1] * 3)
    if version == "standard":
        score = -abs(total)
        if player == "human":
            score = abs(score)
    else:  # misere
        score = abs(total)
        if player == "human":
            score = -abs(score)
    return score


# -----------------------------
# Generate all valid successor states based on move rules
# -----------------------------
def generate_moves(state, version):
    next_states = []
    r, b = state

    if version == "standard":
        # Order: 2R → 2B → 1R → 1B
        if r >= 2: next_states.append([r - 2, b])
        if b >= 2: next_states.append([r, b - 2])
        if r >= 1: next_states.append([r - 1, b])
        if b >= 1: next_states.append([r, b - 1])
    else:
        # Reverse order for misere
        if r >= 1: next_states.append([r - 1, b])
        if b >= 1: next_states.append([r, b - 1])
        if r >= 2: next_states.append([r - 2, b])
        if b >= 2: next_states.append([r, b - 2])

    return next_states


# -----------------------------
# Heuristic evaluation for limited-depth minimax
# -----------------------------
def heuristic_eval(player, state, version):
    test_states = []
    est_score = 0
    red_empty = [0, state[1]]
    blue_empty = [state[0], 0]

    if red_empty not in test_states:
        test_states.append(red_empty)
    if blue_empty not in test_states:
        test_states.append(blue_empty)

    for s in test_states:
        est_score += compute_score(player, s, version)

    return est_score / len(test_states)


# -----------------------------
# Minimax algorithm with alpha-beta pruning
# -----------------------------
def minimax_ab(version, turn, state, depth, alpha=-1e6, beta=1e6):
    if check_end(state, version):
        return compute_score(turn, state, version), None

    if depth == 0:
        return heuristic_eval(turn, state, version), None

    possible_moves = generate_moves(state, version)
    best_move = None

    # Computer is MAX, Human is MIN
    if turn == "computer":
        max_value = float('-inf')
        for next_state in possible_moves:
            value, _ = minimax_ab(version, "human", next_state, depth - 1, alpha, beta)
            if value > max_value:
                max_value = value
                best_move = next_state
            alpha = max(alpha, value)
            if beta <= alpha:
                break
        return max_value, best_move

    else:
        min_value = float('inf')
        for next_state in possible_moves:
            value, _ = minimax_ab(version, "computer", next_state, depth - 1, alpha, beta)
            if value < min_value:
                min_value = value
                best_move = next_state
            beta = min(beta, value)
            if beta <= alpha:
                break
        return min_value, best_move


# -----------------------------
# Human Player Move
# -----------------------------
def player_move(state, version, depth):
    end_flag = check_end(state, version)
    if end_flag != 0:
        if end_flag == 1:
            print("\nHuman wins!")
            print("Score:", abs(compute_score("human", state, version)))
        else:
            print("\nComputer wins!")
            print("Score:", abs(compute_score("computer", state, version)))
        return

    print("\nYour Turn!")
    print(f"Current Piles → Red: {state[0]}, Blue: {state[1]}")
    while True:
        pile_choice = input("Choose a pile (red/blue): ").strip().lower()
        if pile_choice not in ["red", "blue"]:
            print("Invalid pile choice. Try again.")
            continue
        num_remove = int(input("How many marbles to remove (1 or 2)? "))
        if num_remove not in [1, 2]:
            print("Invalid number. Only 1 or 2 allowed.")
            continue

        if pile_choice == "red" and num_remove <= state[0]:
            state[0] -= num_remove
            print(f"You removed {num_remove} red marble(s).")
            break
        elif pile_choice == "blue" and num_remove <= state[1]:
            state[1] -= num_remove
            print(f"You removed {num_remove} blue marble(s).")
            break
        else:
            print("Not enough marbles in that pile. Try again.")

    print("Pile after your move:", state)
    computer_move(state, version, depth)


# -----------------------------
# Computer Player Move
# -----------------------------
def computer_move(state, version, depth):
    end_flag = check_end(state, version)
    if end_flag != 0:
        if end_flag == 1:
            print("\nComputer wins!")
            print("Score:", abs(compute_score("computer", state, version)))
        else:
            print("\nHuman wins!")
            print("Score:", abs(compute_score("human", state, version)))
        return

    print("\nComputer’s Turn...")
    score, chosen_state = minimax_ab(version, "computer", state, depth)

    red_diff = state[0] - chosen_state[0]
    blue_diff = state[1] - chosen_state[1]

    if red_diff > 0:
        print(f"Computer removes {red_diff} red marble(s).")
    elif blue_diff > 0:
        print(f"Computer removes {blue_diff} blue marble(s).")

    state[0], state[1] = chosen_state[0], chosen_state[1]
    print("Pile after computer move:", state)
    player_move(state, version, depth)


# -----------------------------
# Main entry point
# -----------------------------
def main():
    mode = "standard"
    starter = "computer"
    depth = 1000

    try:
        red = int(sys.argv[1])
        blue = int(sys.argv[2])
        if len(sys.argv) > 3:
            mode = sys.argv[3]
        if len(sys.argv) > 4:
            starter = sys.argv[4]
        if len(sys.argv) > 5:
            depth = int(sys.argv[5])
    except (IndexError, ValueError):
        print("Usage: python red_blue_nim.py <num-red> <num-blue> <version> <first-player> <depth>")
        sys.exit(1)

    if depth <= 0:
        print("Depth must be greater than zero.")
        sys.exit(1)

    game_state = [red, blue]
    print("\nStarting Red-Blue Nim!")
    print("Initial Piles:", game_state)
    print(f"Mode: {mode} | First Player: {starter}\n")

    if starter == "human":
        player_move(game_state, mode, depth)
    else:
        computer_move(game_state, mode, depth)


if __name__ == "__main__":
    main()
