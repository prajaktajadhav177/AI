# A* Search Algorithm - 8 Puzzle

from heapq import heappush, heappop

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)

goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def heuristic(state):
    return sum(state[i] != goal[i] for i in range(9))


def solve():
    queue = []
    heappush(queue, (0, start))

    visited = set()

    while queue:
        cost, state = heappop(queue)

        if state == goal:
            print("Goal State Reached!")
            print(state)
            return

        if state in visited:
            continue

        visited.add(state)

        zero = state.index(0)
        moves = []

        if zero >= 3:
            moves.append(zero - 3)
        if zero < 6:
            moves.append(zero + 3)
        if zero % 3 != 0:
            moves.append(zero - 1)
        if zero % 3 != 2:
            moves.append(zero + 1)

        for move in moves:
            new_state = list(state)
            new_state[zero], new_state[move] = (new_state[move], new_state[zero])
            new_state = tuple(new_state)

            if new_state not in visited:
                heappush(queue, (cost + 1 + heuristic(new_state), new_state))

    print("Solution Not Found")


solve()
