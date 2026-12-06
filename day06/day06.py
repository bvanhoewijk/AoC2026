#!/usr/bin/env python3
from pprint import pprint


def part2(dataset):
    grid = load_grid(dataset)

    corners = []
    for node in grid:
        if len(grid[node]) == 2:
            corners.append(node)

    print(corners)
    grid_numbers = {}
    start_corner = corners[1]

    grid_numbers[start_corner] = (0, 0)
    a, b = grid[start_corner]
    grid_numbers[a] = (1, 0)

    queue = set()
    queue.add(a)
    while queue:
        current = queue.pop()
        todo = grid[current]
        r, c = grid_numbers[current]
        for t in todo:
            if t not in grid_numbers:
                if len(grid[t]) == 3:
                    grid_numbers[t] = (r + 1, c)
                    queue.add(t)
                if len(grid[t]) == 2:
                    grid_numbers[t] = (r + 1, c)

    rows = [list(grid_numbers)]
    while len(rows) < len(rows[0]):
        prev_row = rows[-1]
        next_row = []

        for i, node in enumerate(prev_row):
            candidates = set(grid[node])

            # remove left/right neighbours in the current row
            if i > 0:
                candidates.discard(prev_row[i - 1])
            if i < len(prev_row) - 1:
                candidates.discard(prev_row[i + 1])

            # remove node above
            if len(rows) > 1:
                candidates.discard(rows[-2][i])

            next_row.append(candidates.pop())

        rows.append(next_row)

    for y, row in enumerate(rows):
        for x, node in enumerate(row):
            grid_numbers[node] = (x, y)

    variants = all_transformations(grid_numbers, 41)
    target12 = (-18, 29)
    target13 = (9, 5)

    for variant in variants:
        x1, y1 = variant["1"]
        x2, y2 = variant["2"]
        x3, y3 = variant["3"]

        if (x2 - x1, y2 - y1) == target12 and (x3 - x1, y3 - y1) == target13:
            dx = 47 - x1
            dy = 30 - y1

            answer = (
                variant["2026"][0] + dx,
                variant["2026"][1] + dy,
            )

            print("Result part 2: ", answer)
            break


def load_grid(dataset):
    grid = {}

    for connection in dataset:
        start, ends = connection.split("-")
        ends = set(ends.split(","))

        # One direction
        if start in grid:
            grid[start].update(ends)
        else:
            grid[start] = ends

        # Other direction
        for end in ends:
            if end in grid:
                grid[end].add(start)
            else:
                grid[end] = {start}

    return grid


def part1(dataset):
    grid = load_grid(dataset)

    while len(grid) > 1:
        to_remove = []
        for node in grid:
            if len(grid[node]) < 4:
                to_remove.append(node)

        # print("To remove", len(to_remove))
        for item in to_remove:
            del grid[item]

            for node in grid:
                if item in grid[node]:
                    grid[node].remove(item)
    print("Result part 1:", list(grid.keys())[0])


def all_transformations(grid_numbers, N):
    def rot0(x, y):
        return (x, y)

    def rot90(x, y):
        return (N - 1 - y, x)

    def rot180(x, y):
        return (N - 1 - x, N - 1 - y)

    def rot270(x, y):
        return (y, N - 1 - x)

    def mirror(x, y):
        return (N - 1 - x, y)

    rotations = [rot0, rot90, rot180, rot270]

    variants = []

    for rot in rotations:
        # rotation only
        variants.append({node: rot(x, y) for node, (x, y) in grid_numbers.items()})

        # mirrored then rotated
        variants.append(
            {node: rot(*mirror(x, y)) for node, (x, y) in grid_numbers.items()}
        )

    return variants


def main():
    dataset = [item.strip() for item in open("big.txt", "r").readlines()]
    part1(dataset)
    part2(dataset)


if __name__ == "__main__":
    main()
