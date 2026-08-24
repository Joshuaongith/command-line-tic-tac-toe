import random
import math
import json
import time

# File to store the state of who starts the next game
STATE_FILE = "tictactoe_state.json"

BANNER = """
████████ ██  ██████     ████████  █████   ██████     ████████  ██████  ███████ 
   ██    ██ ██             ██    ██   ██ ██             ██    ██   ██ ██       
   ██    ██ ██            ██    ███████ ██            ██    ██   ██ █████    
   ██    ██ ██            ██    ██   ██ ██            ██    ██   ██ ██       
   ██    ██  ██████       ██    ██   ██  ██████       ██     ██████  ███████ 
"""


def clear_screen():
    """Pushes previous content out of view using newlines for maximum compatibility."""
    print('\n' * 50)


def get_and_rotate_starting_player():
    """Reads the current starter and immediately saves the opposite for next time."""
    # 1. Read the current state
    try:
        with open(STATE_FILE, 'r') as f:
            data = json.load(f)
            current_starter = data.get("next_starter", "X")
    except (FileNotFoundError, json.JSONDecodeError):
        current_starter = "X"

    # 2. Figure out who should play NEXT time
    next_starter = 'O' if current_starter == 'X' else 'X'

    # 3. Upload (save) the next starter immediately
    with open(STATE_FILE, 'w') as f:
        json.dump({"next_starter": next_starter}, f)

    # 4. Return the current starter for the active game
    return current_starter


def print_board(board, winning_combo=None):
    """Renders the board, highlighting the winning combo if provided."""
    display_board = list(board)

    # ANSI escape code for Green text only
    HIGHLIGHT = '\033[92m'
    RESET = '\033[0m'

    if winning_combo:
        for index in winning_combo:
            display_board[index] = f"{HIGHLIGHT}{display_board[index]}{RESET}"

    print("\n")
    print(f"  {display_board[0]} | {display_board[1]} | {display_board[2]} ")
    print(" ---+---+---")
    print(f"  {display_board[3]} | {display_board[4]} | {display_board[5]} ")
    print(" ---+---+---")
    print(f"  {display_board[6]} | {display_board[7]} | {display_board[8]} ")
    print("\n")


def get_available_moves(board):
    """Returns a list of indices that are not yet occupied by X or O."""
    return [i for i, spot in enumerate(board) if spot not in ['X', 'O']]


def get_winning_combo(board, player):
    """Checks win conditions and returns the winning combination indices if true."""
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]  # Diagonals
    ]
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == player:
            return condition
    return None


def check_draw(board):
    """Returns True if there are no available moves left."""
    return len(get_available_moves(board)) == 0


# --- AI LOGIC ---

def get_easy_ai_move(board):
    """Tier 1: Completely random available move."""
    return random.choice(get_available_moves(board))


def get_hard_ai_move(board, ai_player, human_player):
    """Tier 2: Rule-based. Checks for immediate win/block, then plays centre/random."""
    for move in get_available_moves(board):
        board_copy = list(board)
        board_copy[move] = ai_player
        if get_winning_combo(board_copy, ai_player):
            return move

    for move in get_available_moves(board):
        board_copy = list(board)
        board_copy[move] = human_player
        if get_winning_combo(board_copy, human_player):
            return move

    if 4 in get_available_moves(board):
        return 4

    return get_easy_ai_move(board)


def minimax(board, depth, is_maximizing, ai_player, human_player):
    """The recursive algorithm for the unbeatable AI."""
    if get_winning_combo(board, ai_player): return 10 - depth
    if get_winning_combo(board, human_player): return depth - 10
    if check_draw(board): return 0

    if is_maximizing:
        best_score = -math.inf
        for move in get_available_moves(board):
            board_copy = list(board)
            board_copy[move] = ai_player
            score = minimax(board_copy, depth + 1, False, ai_player, human_player)
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for move in get_available_moves(board):
            board_copy = list(board)
            board_copy[move] = human_player
            score = minimax(board_copy, depth + 1, True, ai_player, human_player)
            best_score = min(score, best_score)
        return best_score


def get_unbeatable_ai_move(board, ai_player, human_player):
    """Tier 3: Uses Minimax to find the mathematically perfect move."""
    best_score = -math.inf
    best_move = None

    for move in get_available_moves(board):
        board_copy = list(board)
        board_copy[move] = ai_player
        score = minimax(board_copy, 0, False, ai_player, human_player)
        if score > best_score:
            best_score = score
            best_move = move

    return best_move


# --- MAIN GAME LOOP ---

def main():
    first_run = True

    while True:
        # Clear the terminal at the start of every new game ONLY
        clear_screen()

        # Display the banner only once
        if first_run:
            print(BANNER)
            first_run = False

        board = [str(i) for i in range(1, 10)]

        # This will grab the starter AND update the JSON file in one go
        current_player = get_and_rotate_starting_player()
        game_over = False

        print("\n--- NEW GAME ---")
        print("1. 2-Player Mode")
        print("2. Play vs Computer")
        mode = input("Select mode (1 or 2): ").strip()

        difficulty = None
        if mode == '2':
            print("\nSelect AI Difficulty:")
            print("1. Easy (Random)")
            print("2. Hard (Strategic)")
            print("3. Unbeatable (Minimax)")
            difficulty = input("Choose (1/2/3): ").strip()

        print(f"\nPlayer {current_player} starts this round!")

        while not game_over:
            print_board(board)

            is_ai_turn = (mode == '2' and current_player == 'O')

            if is_ai_turn:
                print("Computer is thinking...")
                time.sleep(1)  # 1-second delay for pacing

                human_player = 'X'
                if difficulty == '1':
                    move = get_easy_ai_move(board)
                elif difficulty == '2':
                    move = get_hard_ai_move(board, current_player, human_player)
                else:
                    move = get_unbeatable_ai_move(board, current_player, human_player)
            else:
                try:
                    move_input = input(f"Player {current_player}, choose a position (1-9): ")
                    move = int(move_input) - 1

                    if move not in get_available_moves(board):
                        print("Invalid move or space taken. Try again.")
                        continue
                except ValueError:
                    print("Please enter a valid number.")
                    continue

            board[move] = current_player

            winning_combo = get_winning_combo(board, current_player)

            if winning_combo:
                print("\n--- GAME OVER ---")
                print_board(board, winning_combo)

                if is_ai_turn:
                    print("The Computer wins!")
                else:
                    print(f"Brilliant! Player {current_player} wins!")
                game_over = True
            elif check_draw(board):
                print("\n--- GAME OVER ---")
                print_board(board)
                print("It's a draw!")
                game_over = True
            else:
                current_player = 'O' if current_player == 'X' else 'X'

        # Post-game logic
        play_again = input("\nWould you like to play again? (y/n): ").strip().lower()
        if play_again != 'y':
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()