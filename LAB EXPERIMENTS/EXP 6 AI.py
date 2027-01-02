
from itertools import permutations

# Distance between cities
cities = ['A', 'B', 'C', 'D']

distance = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

start = 0
min_cost = float('inf')
best_route = []

# Generate all possible routes
for route in permutations(range(1, len(cities))):

    current_route = [start] + list(route) + [start]

    cost = 0

    for i in range(len(current_route) - 1):
        cost += distance[current_route[i]][current_route[i+1]]

    if cost < min_cost:
        min_cost = cost
        best_route = current_route

print("Travelling Salesman Problem")
print("Shortest Route:")

for city in best_route:
    print(cities[city], end=" ")

print("\nMinimum Distance:", min_cost)
