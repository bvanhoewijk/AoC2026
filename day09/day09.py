#!/usr/bin/env python3

from re import U


def part1(dataset):
    pass


def part2(dataset):
    pass

def get_value(possible_directions, current, grid):
        left = (0, -1)
        right = (0, 1)
        up = (-1, 0)
        down = (1, 0)

        r, c = current
        lnr, lnc = r + left[0], c + left[1]
        rnr, rnc = r + right[0], c + right[1]
        unr, unc = r + up[0], c + up[1]
        dnr, dnc = r + down[0], c + down[1]


        edges = dict({    
            "|": (True, True, False, False), # UP DOWN LEFT RIGHT
            "-": (False, False, True, True),
            "F": (False, True, False, True),
            "7": (False, True, True, False),
            "L": (True, False, False, True),
            "J": (True, False, True, False),
        })
        inv_map = {v: k for k, v in edges.items()}

        possible = [True, True, True, True]
        if (lnr, lnc) not in grid:
            possible[2] = False
        if (rnr, rnc) not in grid:
            possible[3] = False
        if (unr, unc) not in grid:
            possible[0] = False
        if (dnr, dnc) not in grid:
            possible[1] = False

        if (lnr, lnc) in grid and grid[(lnr, lnc)] in ["|", "7", "J"]:
            possible[2] = False
        if (rnr, rnc) in grid and grid[(rnr, rnc)] in ["|", "F", "L"]:
            possible[3] = False
        if (unr, unc) in grid and grid[(unr, unc)] in ["-", "J"]:
            possible[1] = False
        if (dnr, dnc) in grid and grid[(dnr, dnc)] in ["-", "F"]:
            possible[0] = False

        if sum(possible) == 2:
            return inv_map[tuple(possible)]
        
        return "."

def main():
    dataset = [item.strip() for item in open("small.txt", "r").readlines()]
    grid = dict()
    rowsize = len(dataset)
    colsize = len(dataset[0])
    for r, row in enumerate(dataset):
        for c, value in enumerate(list(row)):
            grid[(r, c)] = value

    
    round = 0

    

    left = (0, -1)
    right = (0, 1)
    up = (-1, 0)
    down = (1, 0)
    dirs = [left, right, up, down]
    while True:
        round += 1
        updates = []
        for r, c in grid:
            trace = grid[(r,c)]
            if trace != ".":
                continue

            possible = []
            for i, d in enumerate(dirs):
                nr, nc = r + d[0], c + d[1]
                if (nr, nc) in grid and grid[(nr, nc)] != "#":
                    possible.append(d)
            
            grid[(r,c)] = get_value(possible, (r,c), grid)
            if grid[(r,c)] != ".":
                updates.append(grid[(r,c)])
            
        
        if not updates:
            print("round ", round, len(updates))
            break
        else:
            print("round ", round, len(updates))
            

    for i in range(rowsize):
        for j in range(colsize):
            print(grid[(i, j)], sep="", end="")
        print()
        

if __name__ == "__main__":
    main()
