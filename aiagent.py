
import numpy as np
import random

# 1. Create environment
grid_size = 4
start = 0
goal = 15
obstacle = 5

# Actions: Up, Down, Left, Right
actions = [0, 1, 2, 3]

# Q-table
Q = np.zeros((16, 4))

# Parameters
alpha = 0.1       # Learning rate
gamma = 0.9       # Discount factor
epsilon = 1.0     # Exploration rate
episodes = 2000

# 2. Function to get next state and reward
def environment(state, action):

    row = state // grid_size
    col = state % grid_size

    if action == 0:       # Up
        row -= 1
    elif action == 1:     # Down
        row += 1
    elif action == 2:     # Left
        col -= 1
    elif action == 3:     # Right
        col += 1

    # Boundary checking
    if row < 0 or row >= grid_size or col < 0 or col >= grid_size:
        return state, -1

    new_state = row * grid_size + col

    # Obstacle
    if new_state == obstacle:
        return state, -5

    # Goal
    if new_state == goal:
        return new_state, 10

    return new_state, -1


# 3. Q-Learning training
for episode in range(episodes):

    state = start

    for step in range(100):

        # Choose action using epsilon-greedy policy
        if random.random() < epsilon:
            action = random.choice(actions)
        else:
            action = np.argmax(Q[state])

        # Perform action
        next_state, reward = environment(state, action)

        # Q-learning update
        Q[state, action] += alpha * (
            reward + gamma * np.max(Q[next_state]) - Q[state, action]
        )

        state = next_state

        if state == goal:
            break

    # Reduce exploration over time
    epsilon = max(0.05, epsilon * 0.995)


# 4. Display learned Q-table
print("\nLearned Q-Table:")
print(np.round(Q, 2))


# 5. Test the trained agent
print("\nAgent's learned path:")

state = start
path = [state]

for step in range(20):

    action = np.argmax(Q[state])
    next_state, reward = environment(state, action)

    if next_state == state:
        # Try the next-best action if the best action gets stuck
        sorted_actions = np.argsort(Q[state])[::-1]

        for a in sorted_actions:
            candidate, r = environment(state, a)
            if candidate != state:
                next_state = candidate
                break

    if next_state == state:
        break

    state = next_state
    path.append(state)

    if state == goal:
        break

print(path)

# 6. Display grid
print("\nFinal Grid:")

for i in range(grid_size):
    for j in range(grid_size):

        cell = i * grid_size + j

        if cell == start:
            print(" S ", end="")
        elif cell == goal:
            print(" G ", end="")
        elif cell == obstacle:
            print(" X ", end="")
        elif cell in path:
            print(" * ", end="")
        else:
            print(" . ", end="")

    print()

if state == goal:
    print("\nSuccess! Agent reached the goal.")
else:
    print("\nAgent could not reach the goal. Try more episodes.")
