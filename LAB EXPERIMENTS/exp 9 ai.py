
import heapq

# Weighted graph
graph = {
    'S': [('A', 1), ('B', 4)],
    'A': [('C', 2), ('D', 5)],
    'B': [('D', 1)],
    'C': [('G', 5)],
    'D': [('G', 3)],
    'G': []
}

def ucs(start, goal):

    priority_queue = [(0, start, [start])]
    visited = {}

    while priority_queue:

        cost, node, path = heapq.heappop(priority_queue)

        if node == goal:
            print("Shortest Path:", path)
            print("Minimum Cost:", cost)
            return

        if node in visited and visited[node] <= cost:
            continue

        visited[node] = cost

        for neighbour, weight in graph[node]:

            new_cost = cost + weight

            heapq.heappush(
                priority_queue,
                (new_cost, neighbour, path + [neighbour])
            )

    print("Goal not found")


ucs('S', 'G')
