
import heapq

goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# Calculate Manhattan Distance
def heuristic(board):
    distance = 0

    for i in range(9):
        if board[i] != 0:
            x = (board[i] - 1) // 3
            y = (board[i] - 1) % 3

            distance += abs(i // 3 - x) + abs(i % 3 - y)

    return distance


# Generate possible moves
def get_moves(board):
    moves = []
    zero = board.index(0)

    row = zero // 3
    col = zero % 3

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in directions:
        r = row + dr
        c = col + dc

        if 0 <= r < 3 and 0 <= c < 3:

            new_pos = r * 3 + c

            new_board = list(board)

            new_board[zero], new_board[new_pos] = (
                new_board[new_pos], new_board[zero]
            )

            moves.append(tuple(new_board))

    return moves


# A* Search
def solve(start):

    pq = [(heuristic(start), 0, start, [start])]
    visited = set()

    while pq:

        f, cost, board, path = heapq.heappop(pq)

        if board in visited:
            continue

        visited.add(board)

        if board == goal:
            return path

        for new_board in get_moves(board):

            if new_board not in visited:

                new_cost = cost + 1
                new_f = new_cost + heuristic(new_board)

                heapq.heappush(
                    pq,
                    (new_f, new_cost, new_board, path + [new_board])
                )

    return None


# Display board
def display(board):
    for i in range(0, 9, 3):
        print(board[i:i+3])
    print()


# Main program
print("Enter 9 numbers (use 0 for blank):")

start = tuple(map(int, input().split()))

path = solve(start)

if path:
    print("\nSolution found!")
    print("Total moves:", len(path) - 1)

    for step, board in enumerate(path):
        print("Step:", step)
        display(board)

else:
    print("No solution found!")
