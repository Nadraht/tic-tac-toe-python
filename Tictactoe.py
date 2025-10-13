from random import randrange
import math

def display_board(board):
    # Your original display function (unchanged)
    for row in board:
        print("+---+---+---+")
        print("|", end="")
        for cell in row:
            print(cell, " |", end="")
        print()
    print("+---+---+---+")

def enter_move(board):
    while True:
        try:
            user_input = int(input("Enter your move: "))
            if user_input < 1 or user_input > 9:
                print("Invalid input. Enter number 1 to 9.")
                continue

            placed = False
            for row in range(3):
                for col in range(3):
                    if board[row][col] == user_input:
                        board[row][col] = "O"
                        placed = True
                        break
                if placed:
                    break
            if placed:
                return board
            else:
                print("This space is already occupied. Try again.")
        except ValueError:
            print("Invalid input. Enter number 1 to 9.")

def make_list_of_free_fields(board):
    free_fields = []
    for row in range(3):
        for col in range(3):
            if board[row][col] not in ["X", "O"]:
                free_fields.append((row, col))
    return free_fields

def victory_for(board, sign):
    # Check rows, columns, and diagonals for victory
    for i in range(3):
        if all(board[i][j] == sign for j in range(3)):
            return True
        if all(board[j][i] == sign for j in range(3)):
            return True
    if all(board[i][i] == sign for i in range(3)):
        return True
    if all(board[i][2-i] == sign for i in range(3)):
        return True
    return False

# ---------------- DIFFICULTY LEVELS ----------------

def draw_move_easy(board):
    """Computer picks a random free cell"""
    free_fields = make_list_of_free_fields(board)
    if free_fields:
        row, col = free_fields[randrange(len(free_fields))]
        board[row][col] = "X"
    return board

def draw_move_normal(board):
    """Computer tries to win, block, or pick randomly"""
    free_fields = make_list_of_free_fields(board)

    # Try to win
    for row, col in free_fields:
        original = board[row][col]  # save original
        board[row][col] = "X"
        if victory_for(board, "X"):
            return board
        board[row][col] = original  # undo (placeholder value)

    # Try to block
    for row, col in free_fields:
        original = board[row][col]
        board[row][col] = "O"
        if victory_for(board, "O"):
            board[row][col] = "X"
            return board
        board[row][col] = original

    # Else pick randomly
    return draw_move_easy(board)

# ------------- HARD LEVEL (MINIMAX) -------------

def minimax(board, depth, is_maximizing):
    """AI looks ahead to find the best move using recursion"""
    if victory_for(board, "X"):
        return 1
    if victory_for(board, "O"):
        return -1
    if not make_list_of_free_fields(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for row, col in make_list_of_free_fields(board):
            original = board[row][col]  # save original
            board[row][col] = "X"
            score = minimax(board, depth + 1, False)
            board[row][col] = original
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for row, col in make_list_of_free_fields(board):
            original = board[row][col]  # save original
            board[row][col] = "O"
            score = minimax(board, depth + 1, True)
            board[row][col] = original 
            best_score = min(score, best_score)
        return best_score

def draw_move_hard(board):
    """Computer uses minimax to find the optimal move"""
    best_score = -math.inf
    best_move = None

    for row, col in make_list_of_free_fields(board):
        original = board[row][col]  # save original
        board[row][col] = "X"
        score = minimax(board, 0, False) # or score = minimax(board, 0, False) + randrange(-1, 2) for easy winning of hard mode
        board[row][col] = original
        if score > best_score:
            best_score = score
            best_move = (row, col)

    if best_move:
        board[best_move[0]][best_move[1]] = "X"
    return board

# ---------------- GAME SETUP ----------------

def play_game(level="normal", player_first=False):
    # Create a fresh board
    board = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    if not player_first:
        board[1][1] = "X"  # Computer takes the center first
        print("Computer starts first!\n")

    while True:
        display_board(board)

        # Check computer win
        if victory_for(board, "X"):
            print("Computer WINS, You LOST!!!")
            return "computer"

        # Player move
        board = enter_move(board)
        display_board(board)

        if victory_for(board, "O"):
            print("You WIN, Computer LOST!!!")
            return "player"

        if not make_list_of_free_fields(board):
            print("It's a DRAW!!!")
            return "draw"

        # Computer move based on difficulty
        if level == "easy":
            board = draw_move_easy(board)
        elif level == "normal":
            board = draw_move_normal(board)
        else:
            board = draw_move_hard(board)
            
        if victory_for(board, "X"):
            display_board(board)
            print("Computer WINS, You LOST!!!")
            return "computer"

        if not make_list_of_free_fields(board):
            display_board(board)
            print("It's a DRAW!!!")
            return "draw"

# ---------------- GAME LOOP ----------------

def main():
    level = input("Choose difficulty (easy / normal / hard): ").lower()
    first_player = False  # computer starts first
    while True:
        winner = play_game(level, first_player)
        again = input("Play again? (y/n): ").lower()
        if again != "y":
            break
        # If player won, they start next round
        # Decide who starts the next round
        if winner == "player":
            first_player = True           # player starts next round
        elif winner == "computer":
            first_player = False          # computer starts next round
        else:  # it's a draw
            # If it was a draw, the one who was NEXT keeps the turn
            first_player = not first_player


# main()
print("dude \ngirl")
