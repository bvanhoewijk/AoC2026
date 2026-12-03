#!/usr/bin/env python3
from itertools import combinations
from pprint import pprint



def load_dataset():
    dataset = [item.strip() for item in open("big.txt", "r").readlines()]
    corners = []
    for i, row in enumerate(dataset):
        for j, col in enumerate(row):
            if col == "#":
                corners.append((i,j))
    return corners

def part1(corners):
    found = []
    for (x1, y1), (x2,y2) in combinations(corners, 2):
        # x-coordinates are equal
        point_c = None
        point_d = None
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
            if point_c in corners and point_d in corners and coordinates not in found:
                # Avoid dups:
                found.append(coordinates)

    print("Part1 Found squares:", len(found))

def part2(corners):
    print(len(list(combinations(corners, 2))))
    pass

def main():
    part1(load_dataset())
    part2(load_dataset())



        

if __name__ == "__main__":
    main()
