
import random

# Q-table stores values for state-action pairs
Q = {}

# Winning combinations
wins = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]

def check_winner(board, player):
    for a, b, c in wins:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

def get_action(state, epsilon):
    available = [i for i in range(9) if state[i] == 0]

    if random.random() < epsilon:
        return random.choice(available)

    values = [Q.get((state, a), 0) for a in available]
    best = max(values)

    choices = [
        a for a in available
        if Q.get((state, a), 0) == best
    ]

    return random.choice(choices)

def train():
    alpha = 0.5
    gamma = 0.9
    epsilon = 0.2

    for episode in range(20000):
        board = [0] * 9
        state = tuple(board)
        history = []

        while True:
            action = get_action(state, epsilon)
            history.append((state, action))

            board = list(state)
            board[action] = 1
            new_state = tuple(board)

            if check_winner(board, 1):
                reward = 10
                break

            if 0 not in board:
                reward = 5
                break

            # Opponent plays randomly
            opponent = random.choice(
                [i for i in range(9) if board[i] == 0]
            )
            board[opponent] = -1

            if check_winner(board, -1):
                reward = -10
                break

            if 0 not in board:
                reward = 5
                break

            state = tuple(board)

        # Update Q-values in reverse order
        for s, a in reversed(history):
            old = Q.get((s, a), 0)
            future = max(
                [Q.get((s2, a2), 0)
                 for a2 in range(9) if s2[a2] == 0],
                default=0
            ) if 's2' in locals() else 0

            Q[(s, a)] = old + alpha * (reward + gamma * future - old)
            reward = 0

    print("Training completed!")

def play():
    board = [0] * 9

    while True:
        print("\nBoard:")
        for i in range(0, 9, 3):
            print(board[i:i+3])

        # Human plays
        move = int(input("Enter position (0-8): "))

        if move < 0 or move > 8 or board[move] != 0:
            print("Invalid move!")
            continue

        board[move] = -1

        if check_winner(board, -1):
            print("You win!")
            break

        if 0 not in board:
            print("Draw!")
            break

        # AI plays
        state = tuple(board)
        action = get_action(state, 0)

        board[action] = 1
        print("AI chose:", action)

        if check_winner(board, 1):
            print("AI wins!")
            break

        if 0 not in board:
            print("Draw!")
            break

train()
play()
