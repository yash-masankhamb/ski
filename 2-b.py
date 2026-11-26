
# Tic Tac Toe using Minimax and Alpha-Beta Pruning

board = [" " for i in range(9)]

# Display the board
def display():
    print()
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
        if i < 6:
            print("---------")
    print()


# Check winner
def check_winner():
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] != " ":
            return board[a]

    return None


# Check draw
def is_draw():
    return " " not in board and check_winner() is None


# Minimax with Alpha-Beta Pruning
def minimax(is_max, alpha, beta):

    winner = check_winner()

    if winner == "O":
        return 1

    if winner == "X":
        return -1

    if is_draw():
        return 0

    if is_max:
        best = -100

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"

                score = minimax(False, alpha, beta)

                board[i] = " "

                best = max(best, score)
                alpha = max(alpha, best)

                if beta <= alpha:
                    break

        return best

    else:
        best = 100

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"

                score = minimax(True, alpha, beta)

                board[i] = " "

                best = min(best, score)
                beta = min(beta, best)

                if beta <= alpha:
                    break

        return best


# AI makes the best move
def ai_move():

    best_score = -100
    move = -1

    for i in range(9):
        if board[i] == " ":

            board[i] = "O"

            score = minimax(False, -100, 100)

            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    if move != -1:
        board[move] = "O"


# Main game
print("TIC TAC TOE")
print("You are X and AI is O")

while True:

    display()

    # Human move
    pos = int(input("Enter position (1-9): ")) - 1

    if pos < 0 or pos >= 9 or board[pos] != " ":
        print("Invalid move! Try again.")
        continue

    board[pos] = "X"

    if check_winner() == "X":
        display()
        print("You win!")
        break

    if is_draw():
        display()
        print("Match Draw!")
        break

    # AI move
    ai_move()

    print("\nAI played:")

    if check_winner() == "O":
        display()
        print("AI wins!")
        break

    if is_draw():
        display()
        print("Match Draw!")
        break
