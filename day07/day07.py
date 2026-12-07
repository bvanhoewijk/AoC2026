#!/usr/bin/env python3


def midpoint(p1, p2):
    return (p1[0] + p2[0]) // 2, (p1[1] + p2[1]) // 2


def part1(dataset, target):
    coordinates = {}
    while True:
        to_remove = set()
        for item in dataset:
            if " at " in item:
                items = item.split(" ")
                id = items[0]

                coordinates[id] = tuple(map(int, items[3].split(",")))
                to_remove.add(item)
            if " from " in item:
                items = item.split(" ")
                id = items[0]
                dx, dy = tuple(map(int, items[2].split(",")))
                dependency = items[4]

                if dependency in coordinates:
                    old_x, old_y = coordinates[dependency]
                    coordinates[id] = old_x + dx, old_y + dy
                    to_remove.add(item)
            if " between " in item:
                items = item.split(" ")
                id = items[0]
                dependency1 = items[3]
                dependency2 = items[5]

                if dependency1 in coordinates and dependency2 in coordinates:
                    coordinates[id] = midpoint(
                        coordinates[dependency1], coordinates[dependency2]
                    )
                    to_remove.add(item)
        # Break out the loop if nothing can be done anymore
        if len(to_remove) > 0:
            dataset -= to_remove
        else:
            break
    if target in coordinates:
        print(f"{target} at {coordinates[target][0]},{coordinates[target][1]}")


def part2(dataset):
    pass


def main():
    dataset = set(item.strip() for item in open("small.txt", "r").readlines())
    part1(dataset, "SHOVEL")


if __name__ == "__main__":
    main()
