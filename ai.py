import numpy as np
import random

#parameters
alpha=0.1 #learning rate
gamma=0.9 #discount factor
epsilon=1.0 #exploration rate
episodes=2000

grid_size=4
start=0
goal=15
obstacle=5

actions=[0,1,2,3]

q=np.zeros((16,4))


def environment(state,action):
    row=state//grid_size
    col=state%grid_size

    if action == 0:       # Up
        row -= 1
    elif action == 1:     # Down
        row += 1
    elif action == 2:     # Left
        col -= 1
    elif action == 3:     # Right
        col += 1

    if row < 0 or row >= grid_size or col < 0 or col >= grid_size:
        return state, -1

    new_state=row*grid_size+col

    if new_state==obstacle:
        return state,-5
    if new_state==goal:
        return state,10

    return new_state,-1

#Q-learning training

for i in range(episodes):
    state=start
    for j in range(100):

        if random.random()<epsilon:
            action=random.choice(actions)
        else:
            action=np.argmax(q[state])
        
        next_state,reward=environment(state,action)

        q[state,action]+=alpha*(reward+gamma*np.max(q[next_state])-q[state,action])
        state=next_state
        if state==goal:
            break
    
    epsilon=max(0.05,epsilon*.995)

print("Learned Q-table \n")
print(np.round(q,2))


