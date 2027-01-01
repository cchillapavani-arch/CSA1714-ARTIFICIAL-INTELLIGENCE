
from collections import deque

def water_jug():
    capacity4 = 4
    capacity3 = 3

    start = (0, 0)
    queue = deque([(start, [])])
    visited = {start}

    while queue:
        (x, y), path = queue.popleft()

        if x == 2:
            print("Solution Found!")
            for step in path + [(x, y)]:
                print(step)
            return

        next_states = [
            (capacity4, y),       # Fill 4-gallon jug
            (x, capacity3),       # Fill 3-gallon jug
            (0, y),               # Empty 4-gallon jug
            (x, 0),               # Empty 3-gallon jug
            (x - min(x, capacity3-y),
             y + min(x, capacity3-y)),  # Pour 4 into 3
            (x + min(y, capacity4-x),
             y - min(y, capacity4-x))   # Pour 3 into 4
        ]

        for state in next_states:
            if state not in visited:
                visited.add(state)
                queue.append((state, path + [(x, y)]))

water_jug()
