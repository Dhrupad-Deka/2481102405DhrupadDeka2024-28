
# Tic Tac Toe using Minimax Algorithm

board = [" "] * 9


# Display board
def print_board():
    print()

    for i in range(0, 9, 3):
        print(" " + " | ".join(board[i:i+3]))

        if i < 6:
            print("---+---+---")

    print()


# Check winner
def check_winner(player):

    winning_positions = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_positions:

        if board[a] == board[b] == board[c] == player:
            return True

    return False


# Check draw
def is_draw():
    return " " not in board


# Minimax algorithm
def minimax(is_maximizing):

    # AI wins
    if check_winner("O"):
        return 1

    # Human wins
    if check_winner("X"):
        return -1

    # Draw
    if is_draw():
        return 0

    if is_maximizing:

        best_score = -float("inf")

        for i in range(9):

            if board[i] == " ":

                board[i] = "O"

                score = minimax(False)

                board[i] = " "

                best_score = max(best_score, score)

        return best_score

    else:

        best_score = float("inf")

        for i in range(9):

            if board[i] == " ":

                board[i] = "X"

                score = minimax(True)

                board[i] = " "

                best_score = min(best_score, score)

        return best_score


# Find best move for AI
def best_move():

    best_score = -float("inf")
    move = -1

    for i in range(9):

        if board[i] == " ":

            board[i] = "O"

            score = minimax(False)

            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    return move


# Main game
print("TIC TAC TOE")
print("You are X, Computer is O")

print("Positions:")
print(" 1 | 2 | 3")
print("---+---+---")
print(" 4 | 5 | 6")
print("---+---+---")
print(" 7 | 8 | 9")

while True:

    print_board()

    # Human turn
    try:
        position = int(input("Enter position (1-9): ")) - 1

        if position < 0 or position >= 9 or board[position] != " ":
            print("Invalid position! Try again.")
            continue

    except ValueError:
        print("Enter a valid number!")
        continue

    board[position] = "X"

    if check_winner("X"):
        print_board()
        print("Congratulations! You win!")
        break

    if is_draw():
        print_board()
        print("Game Draw!")
        break

    # AI turn
    print("Computer is thinking...")

    position = best_move()
    board[position] = "O"

    if check_winner("O"):
        print_board()
        print("Computer Wins!")
        break

    if is_draw():
        print_board()
        print("Game Draw!")
        break
