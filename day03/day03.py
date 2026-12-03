#!/usr/bin/env python3
from itertools import combinations
from pprint import pprint



def load_dataset(file="big.txt"):
    dataset = [item.strip() for item in open(file, "r").readlines()]
    corners = []
    for i, row in enumerate(dataset):
        for j, col in enumerate(row):
            if col == "#":
                corners.append((i,j))
    return corners

def part1(corners):
    found = []
    a = 0
    for (x1, y1), (x2,y2) in combinations(corners, 2):
        if x1 < x2:
            continue
        if y2 < y1:
            continue
        
        # x-coordinates are equal
        point_c = None
        point_d = None

        a += 1

        if (x1 == x2):
            point_c = ((x1 + y2 - y1), y1)
            point_d = ((x2 + y2 - y1), y2)

        # y-coordinates are equal
        elif (y1 == y2):
            point_c = (x1, (y1 + x2 - x1))
            point_d = (x2,  y2 + x2 - x1)

        # If the given coordinates forms a diagonal:
        elif (abs(x2 - x1) == abs(y2 - y1)):
            point_c = (x1, y2)
            point_c = (x2, y1)

        else:
            # Otherwise no points
            pass

        # If points defined, define the square
        if point_c and point_d:
            coordinates = [(x1, y1), (x2, y2), (point_c), (point_d)]
            coordinates = sorted(coordinates)

            # If points exist in dataset:
            if point_c in corners and point_d in corners:
                # Avoid dups:
                found.append(coordinates)

    print("Part1  Found squares:", len(found))

def part1b(corners):
    corners = set(corners)
    found = set()

    for (x1, y1), (x2, y2) in combinations(corners, 2):

        # Only consider horizontal sides
        if y1 != y2:
            continue

        # Side length
        side = abs(x2 - x1)

        # Check square above
        point_c = (x2, y1 + side)
        point_d = (x1, y1 + side)

        if point_c in corners and point_d in corners:
            square = tuple(sorted([(x1, y1),(x2, y2), point_c,point_d]))
            found.add(square)

    print("Part1b Found squares:", len(found))

def part2(corners):
    corners = set(corners)
    found = set()

    for (x1, y1), (x2, y2) in combinations(corners, 2):

        # Vector forming one side
        dx = x2 - x1
        dy = y2 - y1

        # Rotate vector 90 degrees:
        #
        # (dx, dy) -> (-dy, dx)
        #
        # A ---- B
        # |      |
        # D ---- C

        point_c = (x2 - dy, y2 + dx)
        point_d = (x1 - dy, y1 + dx)

        if point_c in corners and point_d in corners:
            square = tuple(sorted([(x1, y1),(x2, y2), point_c,point_d]))
            found.add(square)

    print("Part2  Found squares:", len(found))

def main():
    part1(load_dataset())
    part1b(load_dataset())
    part2(load_dataset())
    


if __name__ == "__main__":
    main()
