#!/usr/bin/env python3

def part1(dataset):
    pass


def part2(dataset):
    pass

def get_value(possible_directions, current, grid):
        left = (0, -1)
        right = (0, 1)
        up = (-1, 0)
        down = (1, 0)

        if len(possible_directions) == 2:       
            if right in possible_directions and down in possible_directions:
                return "F"

            if down in possible_directions and left in possible_directions:
                return "7"
            
            if up in possible_directions and right in possible_directions:
                return "L"
            
            if up in possible_directions and left in possible_directions:
                return "J"
            
            if left in possible_directions and right in possible_directions:
                return "-"
            
            if up in possible_directions and down in possible_directions:
                return "|"
        elif len(possible_directions)== 3:
            if left in possible_directions and right in possible_directions:
                r, c = current
                if grid[r+left[0], c+left[1]] in ["F", "L"] and grid[r+right[0], c+right[1]] in ["J", "7"]:
                    return "-"
            if up in possible_directions and down in possible_directions:
                r, c = current
                if grid[r+up[0], c+up[1]] in ["7", "F"] and grid[r+down[0], c+down[1]] in ["L", "J"]:
                    return "|"
                if grid[r+up[0], c+up[1]] in ["F"] and grid[r+down[0], c+down[1]] in ["F"]:
                    return "L"
                if grid[r+up[0], c+up[1]] in ["L"] and grid[r+down[0], c+down[1]] in ["L"]:
                    return "F"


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

    

    l = (0, -1)
    r = (0, 1)
    u = (-1, 0)
    d = (1, 0)
    dirs = [l, u, r, d]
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
