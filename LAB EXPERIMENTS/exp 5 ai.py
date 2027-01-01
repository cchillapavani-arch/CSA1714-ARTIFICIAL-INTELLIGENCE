
# Missionaries and Cannibals Problem using DFS

def is_valid(m, c):
    # Check the number of people
    if m < 0 or c < 0 or m > 3 or c > 3:
        return False

    # Check left bank
    if m > 0 and c > m:
        return False

    # Check right bank
    mr = 3 - m
    cr = 3 - c

    if mr > 0 and cr > mr:
        return False

    return True


# Possible boat movements
moves = [
    (1, 0),  # 1 Missionary
    (2, 0),  # 2 Missionaries
    (0, 1),  # 1 Cannibal
    (0, 2),  # 2 Cannibals
    (1, 1)   # 1 Missionary and 1 Cannibal
]

visited = set()
path = []

def dfs(state):

    if state == (0, 0, 0):
        path.append(state)
        return True

    visited.add(state)
    path.append(state)

    m, c, boat = state

    for dm, dc in moves:

        if boat == 1:
            # Boat moves from left to right
            new_state = (m - dm, c - dc, 0)

        else:
            # Boat moves from right to left
            new_state = (m + dm, c + dc, 1)

        if is_valid(new_state[0], new_state[1]):

            if new_state not in visited:

                if dfs(new_state):
                    return True

    path.pop()
    return False


# Initial state: 3M, 3C, boat on left
start = (3, 3, 1)

print("Missionaries and Cannibals Problem")
print("----------------------------------")

if dfs(start):

    print("Solution Found!")
    print("\nSequence of Valid States:\n")

    for state in path:
        m, c, boat = state

        print("Left Bank:", m, "Missionaries,", c,
              "Cannibals")

        print("Right Bank:", 3-m, "Missionaries,", 3-c,
              "Cannibals")

        if boat == 1:
            print("Boat Position: Left Bank")
        else:
            print("Boat Position: Right Bank")

        print("--------------------------")

else:
    print("No solution found!")
