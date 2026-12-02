#!/usr/bin/env python3



def dist(pos1, pos2):
    if pos1 == pos2:
        return 6
    return (pos2 - pos1) % 6

def part1():
    translation = dict(zip(list("roygbv"), range(1, 7)))

    # Small
    dataset = "vvvvvv"

    # Big
    dataset = open("big.txt", "r").readlines()[0]
    
    instructions = [translation[x] for x in dataset]
    
    previous = 1
    distance = 0
    for ins in instructions:
        distance += dist(previous, ins)
        previous = ins

    print("Part 1:", distance)

def part2():
    translation = dict(zip(list("roygbv"), range(1, 7)))

    # Small
    dataset = "groovyyoyo"
    dataset = "roygbvroygbvroygbv"
    dataset = "rvvvbg"

    # Big
    dataset = open("big.txt", "r").readlines()[0]
    
    instructions = [translation[x] for x in dataset]
    instructions = sorted(instructions, reverse=True)

    previous = 1
    distance = 1
    for ins in instructions:
        distance += dist(previous, ins)
        previous = ins

    print("Part 2:", distance)

def main():
    part1()
    part2()



if __name__ == "__main__":
    main()
