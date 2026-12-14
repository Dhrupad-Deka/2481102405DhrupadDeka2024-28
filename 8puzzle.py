
import heapq

# Standard Goal State
GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


# Check whether the puzzle is solvable
def is_solvable(state):

    numbers = [x for x in state if x != 0]
    inversions = 0

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):

            if numbers[i] > numbers[j]:
                inversions += 1

    return inversions % 2 == 0


# Calculate Manhattan Distance
def heuristic(state):

    distance = 0

    for i in range(9):

        value = state[i]

        if value != 0:

            goal_index = GOAL.index(value)

            current_row = i // 3
            current_col = i % 3

            goal_row = goal_index // 3
            goal_col = goal_index % 3

            distance += abs(current_row - goal_row)
            distance += abs(current_col - goal_col)

    return distance


# Generate neighboring states
def get_neighbors(state):

    neighbors = []

    zero = state.index(0)

    row = zero // 3
    col = zero % 3

    moves = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    for dr, dc in moves:

        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:

            new_index = new_row * 3 + new_col

            new_state = list(state)

            # Swap blank tile with adjacent tile
            new_state[zero], new_state[new_index] = (
                new_state[new_index], new_state[zero]
            )

            neighbors.append(tuple(new_state))

    return neighbors


# Display puzzle
def print_puzzle(state):

    for i in range(0, 9, 3):
        print(*state[i:i+3])

    print()


# Reconstruct solution path
def reconstruct_path(parent, state):

    path = []

    while state is not None:

        path.append(state)
        state = parent[state]

    return path[::-1]


# A* Search Algorithm
def solve_puzzle(start):

    # Priority queue: (f, g, state)
    pq = []

    heapq.heappush(
        pq, (heuristic(start), 0, start)
    )

    # Best known cost to reach each state
    g_score = {start: 0}

    # Parent dictionary
    parent = {start: None}

    while pq:

        f, g, current = heapq.heappop(pq)

        # Ignore outdated queue entries
        if g != g_score.get(current):
            continue

        # Goal reached
        if current == GOAL:

            path = reconstruct_path(parent, current)

            print("\nSolution Found!")
            print("Total Moves:", len(path) - 1)
            print("\nSteps:\n")

            for step, state in enumerate(path):

                print("Step", step)
                print_puzzle(state)

            return True

        # Explore neighboring states
        for neighbor in get_neighbors(current):

            new_g = g + 1

            if new_g < g_score.get(neighbor, float("inf")):

                g_score[neighbor] = new_g
                parent[neighbor] = current

                new_f = new_g + heuristic(neighbor)

                heapq.heappush(
                    pq, (new_f, new_g, neighbor)
                )

    print("No solution exists.")
    return False


# Main Program
print("8 PUZZLE USING A* SEARCH")
print("Enter numbers from 0 to 8.")
print("Use 0 for the blank space.\n")

try:

    start = tuple(
        int(input("Enter value: ")) for _ in range(9)
    )

    # Validate input
    if len(set(start)) != 9 or set(start) != set(range(9)):

        print("\nInvalid input!")
        print("Enter every number from 0 to 8 exactly once.")

    elif not is_solvable(start):

        print("\nThis puzzle is not solvable!")

    else:

        solve_puzzle(start)

except ValueError:

    print("Invalid input! Please enter integers only.")
