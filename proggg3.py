def get_moves(state):
    moves = []

    zero = state.index(0)
    row, col = divmod(zero, 3)

    directions = [
        (-1, 0),   # Up
        (1, 0),    # Down
        (0, -1),   # Left
        (0, 1)     # Right
    ]

    for dr, dc in directions:
        r, c = row + dr, col + dc

        if 0 <= r < 3 and 0 <= c < 3:
            new_zero = r * 3 + c
            new_state = list(state)

            new_state[zero], new_state[new_zero] = \
                new_state[new_zero], new_state[zero]

            moves.append(tuple(new_state))

    return moves


# Check whether the puzzle is solvable
def is_solvable(state):
    numbers = [x for x in state if x != 0]

    inversions = 0

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] > numbers[j]:
                inversions += 1

    # For a 3x3 puzzle, even number of inversions = solvable
    return inversions % 2 == 0


# Depth First Search
def dfs(start, goal, max_nodes=100000):
    stack = [(start, [start])]
    visited = set()

    while stack and len(visited) < max_nodes:
        state, path = stack.pop()

        if state == goal:
            return path

        if state in visited:
            continue

        visited.add(state)

        for new_state in get_moves(state):
            if new_state not in visited:
                stack.append(
                    (new_state, path + [new_state])
                )

    return None


# Depth Limited Search
def dls(state, goal, limit, path):
    if state == goal:
        return path

    if limit == 0:
        return None

    for new_state in get_moves(state):

        if new_state not in path:

            result = dls(
                new_state,
                goal,
                limit - 1,
                path + [new_state]
            )

            if result:
                return result

    return None


# Iterative Deepening DFS
def iddfs(start, goal, max_depth=20):

    for depth in range(max_depth + 1):

        result = dls(
            start,
            goal,
            depth,
            [start]
        )

        if result:
            return result

    return None


# Print solution
def print_solution(solution):

    if solution is None:
        print("No solution found.")
        return

    print("Solution found!")
    print("Moves:", len(solution) - 1)

    for state in solution:
        print()
        print(state[0:3])
        print(state[3:6])
        print(state[6:9])


# Goal state
goal = (
    1, 2, 3,
    4, 5, 6,
    7, 8, 0
)


# Test cases
test_cases = [

    # Test Case 1 - Already solved
    (
        1, 2, 3,
        4, 5, 6,
        7, 8, 0
    ),

    # Test Case 2 - 1 move away
    (
        1, 2, 3,
        4, 5, 6,
        7, 0, 8
    ),

    # Test Case 3 - 2 moves away
    (
        1, 2, 3,
        4, 5, 6,
        0, 7, 8
    ),

    # Test Case 4 - 4 moves away
    (
        1, 2, 3,
        5, 0, 6,
        4, 7, 8
    )
]


# Run test cases
for i, start in enumerate(test_cases, 1):

    print("\n==============================")
    print("TEST CASE", i)
    print("==============================")

    # Check solvability first
    if not is_solvable(start):
        print("This puzzle is NOT solvable.")
        continue

    print("\nInitial State:")
    print(start[0:3])
    print(start[3:6])
    print(start[6:9])

    print("\nDFS:")
    print_solution(dfs(start, goal))

    print("\nIDDFS:")
    print_solution(iddfs(start, goal, max_depth=20))
