
import random
import math

# 1. Define the problem
cities = ['A', 'B', 'C', 'D', 'E']

distance = [
    [0, 10, 15, 20, 12],
    [10, 0, 35, 25, 17],
    [15, 35, 0, 30, 28],
    [20, 25, 30, 0, 18],
    [12, 17, 28, 18, 0]
]

n = len(cities)

# 2. Initialize parameters
num_nests = 10
iterations = 100
Pa = 0.25

# 3. Initialize population
# Random keys represent possible city orders

def create_nest():
    return [random.random() for _ in range(n - 1)]


# Convert random keys into a route
def decode(nest):

    order = sorted(
        range(1, n),
        key=lambda i: nest[i - 1]
    )

    return [0] + order + [0]


# 4. Evaluate fitness
def fitness(nest):

    route = decode(nest)

    total_distance = 0

    for i in range(len(route) - 1):
        total_distance += distance[
            route[i]][route[i + 1]]

    return total_distance


# Initialize nests
nests = [
    create_nest()
    for _ in range(num_nests)
]

# Find the best nest
best_nest = min(nests, key=fitness)
best_distance = fitness(best_nest)


# 5 and 6. Cuckoo Search iterations
for iteration in range(iterations):

    for i in range(num_nests):

        # Generate a new solution using
        # Levy-flight-inspired random movement
        new_nest = nests[i][:]

        for j in range(n - 1):

            step = random.gauss(0, 1)

            new_nest[j] += 0.1 * step

        # Keep random keys within range
        new_nest = [
            max(0, min(1, x))
            for x in new_nest
        ]

        # Compare new nest with an existing nest
        k = random.randrange(num_nests)

        if fitness(new_nest) < fitness(nests[k]):
            nests[k] = new_nest

    # Abandon a fraction of poor nests
    for i in range(num_nests):

        if random.random() < Pa:

            nests[i] = create_nest()

    # Update the best solution
    current_best = min(nests, key=fitness)

    if fitness(current_best) < best_distance:

        best_nest = current_best[:]
        best_distance = fitness(best_nest)

    print(
        "Iteration:", iteration + 1,
        "Best Distance:", best_distance
    )


# 7. Output the best solution
best_route = decode(best_nest)

print("\nOptimal Travelling Route:")

print(
    " -> ".join(cities[i] for i in best_route)
)

print("Minimum Travel Distance:", best_distance)
