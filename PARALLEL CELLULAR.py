
import random

# 1. Define the problem
grid_size = 5
start = (0, 0)
goal = (4, 4)

obstacles = [(1, 1), (2, 1), (3, 3)]

# 2. Initialize parameters
population_size = 4
iterations = 10
obstacle_penalty = 100

# Generate valid random paths
def generate_path():
    path = [start]
    current = start

    while current != goal:
        x, y = current

        moves = [
            (x + 1, y),
            (x, y + 1),
            (x - 1, y),
            (x, y - 1)
        ]

        valid = [
            p for p in moves
            if 0 <= p[0] < grid_size
            and 0 <= p[1] < grid_size
            and p not in obstacles
            and p not in path
        ]

        if not valid:
            return generate_path()

        # Prefer moves closer to the goal
        valid.sort(
            key=lambda p: abs(goal[0] - p[0])
            + abs(goal[1] - p[1])
        )

        # Randomly choose among promising moves
        current = random.choice(valid[:2])
        path.append(current)

    return path


# 3. Initialize population
population = [
    generate_path()
    for _ in range(population_size)
]


# 4. Evaluate fitness
def fitness(path):
    return len(path) - 1


# 5. Update states using neighboring cells
def update_population(population):
    updated = []

    for i in range(len(population)):
        # Neighboring cells in circular arrangement
        left = population[(i - 1) % len(population)]
        right = population[(i + 1) % len(population)]

        # Select the best neighboring solution
        best_neighbor = min(
            [left, right, population[i]],
            key=fitness
        )

        # Generate a new candidate path
        new_path = generate_path()

        # Keep the better solution
        if fitness(new_path) < fitness(best_neighbor):
            updated.append(new_path)
        else:
            updated.append(best_neighbor[:])

    return updated


# 6. Iterate
best_path = None

for iteration in range(iterations):

    population = update_population(population)

    current_best = min(population, key=fitness)

    if best_path is None or fitness(current_best) < fitness(best_path):
        best_path = current_best[:]

    print("Iteration:", iteration + 1)
    print("Best path length:", fitness(best_path))


# 7. Output the best solution
print("\nOptimized Robot Path:")
print(best_path)

print("Total steps:", fitness(best_path))

# Display the grid
print("\nGrid Representation:")

for i in range(grid_size):
    row = []

    for j in range(grid_size):
        position = (i, j)

        if position == start:
            row.append("S")
        elif position == goal:
            row.append("G")
        elif position in obstacles:
            row.append("#")
        elif position in best_path:
            row.append("*")
        else:
            row.append(".")

    print(" ".join(row))
