SHAPES = {
    "|": (True, True, False, False),   # U D L R
    "-": (False, False, True, True),
    "F": (False, True, False, True),
    "7": (False, True, True, False),
    "L": (True, False, False, True),
    "J": (True, False, True, False),
}

DIRS = [
    (-1, 0),  # up
    (1, 0),   # down
    (0, -1),  # left
    (0, 1),   # right
]

OPPOSITE = [1, 0, 3, 2]


def candidate_shapes(grid, pos):
    r, c = pos
    candidates = []

    for shape, conn in SHAPES.items():
        valid = True

        for d in range(4):
            dr, dc = DIRS[d]
            nr, nc = r + dr, c + dc

            my_conn = conn[d]

            # Off board
            if (nr, nc) not in grid:
                if my_conn:
                    valid = False
                    break
                continue

            neighbour = grid[(nr, nc)]

            # Obstruction
            if neighbour == "#":
                if my_conn:
                    valid = False
                    break
                continue

            # Known trace
            if neighbour in SHAPES:
                neighbour_conn = SHAPES[neighbour][OPPOSITE[d]]

                # If I connect, neighbour must connect back.
                if my_conn and not neighbour_conn:
                    valid = False
                    break

                # If neighbour connects to me, I must connect back.
                if neighbour_conn and not my_conn:
                    valid = False
                    break

        if valid:
            candidates.append(shape)

    return candidates


def solve(grid):
    changed = True

    while changed:
        changed = False
        updates = {}

        for (r, c) in grid:
            if grid[(r, c)] != ".":
                continue

            candidates = candidate_shapes(
                grid,
                (r, c),
            )

            if len(candidates) == 1:
                updates[(r, c)] = candidates[0]

        for pos, value in updates.items():
            grid[pos] = value
            changed = True

    return grid


def print_grid(grid, rows, cols):
    for r in range(rows):
        print("".join(grid[(r, c)] for c in range(cols)))
        
def part1():
    dataset = [line.rstrip() for line in open("big.txt")]
    
    rows = len(dataset)
    cols = len(dataset[0])

    grid = {}

    for r, row in enumerate(dataset):
        for c, value in enumerate(row):
            grid[(r, c)] = value

    grid = solve(grid)
    print_grid(grid,rows, cols)
    cost = {"|" : 2, "-" : 3, "F": 5, "7": 7, "L" : 11, "J": 13, "." : 0, "#" : 0}
    total = 0
    for (r, c) in grid:
        base_cost = cost[grid[r,c]]
        total += base_cost * (1+r+1000*c)
    print(total)

def main():
    part1()

if __name__ == "__main__":
    main()
