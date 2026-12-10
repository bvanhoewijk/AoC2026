#!/usr/bin/env python3
from collections import deque

def part1(dataset):
    pass


def part2(dataset):
    pass

def parse_grid(input):
    grid = list()
    starts = list()
    shelters = list()
    for i, row in enumerate(input.split("\n")):
        for j, value in enumerate(row):
            if value == "@":
                starts.append((i,j))
                grid.append((i,j))
            elif value == "S":
                shelters.append((i,j))
                grid.append((i,j))
            elif value == ".":
                grid.append((i,j))
    return grid, starts, shelters


dirs = [
    (-1, 0),  # Forward ^
    (1, 0),  # Down    v
    (0, 1),  # Right   >
    (0, -1),  # Left    <
]




# Modified from: 
# https://github.com/bvanhoewijk/AoC2024/blob/main/day20/day20.py
def bfs(start, ends, pathblocks):
    dirs_dict = dict(zip(dirs, "^v><"))

    visited = {start}
    queue = deque([(start, [(start, ">", 0)], 0)])

    while queue:
        current, path, cost = queue.popleft()
        r, c = current

        for dr, dc in dirs:
            next_pos = (r + dr, c + dc)
            symbol = dirs_dict[(dr, dc)]
            new_cost = cost + 1

            if next_pos in ends:
                return path + [(next_pos, symbol, new_cost)]

            if next_pos in pathblocks and next_pos not in visited:
                visited.add(next_pos)
                new_path = path + [(next_pos, symbol, new_cost)]
                queue.append((next_pos, new_path, new_cost))

    return None

def main():
    dataset = "".join(open("big.txt", "r").readlines())

    total = 1
    for region in  dataset.split("\n\n"):
        grid, starts, shelters = parse_grid(region)
        result = 0
        for start in starts:
            res = bfs(start, shelters, grid)
            result += res[-1][-1]
        total *= result
    print(total)

if __name__ == "__main__":
    main()
