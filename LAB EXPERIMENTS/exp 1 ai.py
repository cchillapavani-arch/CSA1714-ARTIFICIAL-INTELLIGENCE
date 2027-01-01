
from collections import deque

# Initial and goal configurations
initial = (1, 2, 3,
           4, 0, 6,
           7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

def get_neighbors(state):
    neighbors = []
    pos = state.index(0)
    row, col = divmod(pos, 3)

    moves = [(-1, 0), (1, 0),
             (0, -1), (0, 1)]

    for dr, dc in moves:
        r, c = row + dr, col + dc

        if 0 <= r < 3 and 0 <= c < 3:
            new_pos = r * 3 + c
            new_state = list(state)

            new_state[pos], new_state[new_pos] = (
                new_state[new_pos], new_state[pos]
            )

            neighbors.append(tuple(new_state))

    return neighbors

def solve_puzzle():
    queue = deque([(initial, [initial])])
    visited = {initial}

    while queue:
        state, path = queue.popleft()

        if state == goal:
            print("Solution Found!")
            for step in path:
                for i in range(0, 9, 3):
                    print(step[i:i+3])
                print()
            return

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    print("No solution found!")

solve_puzzle()
