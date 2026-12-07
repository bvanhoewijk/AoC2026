#!/usr/bin/env python3
import z3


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
            elif " from " in item:
                items = item.split(" ")
                id = items[0]
                dx, dy = tuple(map(int, items[2].split(",")))
                dependency = items[4]

                if dependency in coordinates:
                    old_x, old_y = coordinates[dependency]
                    coordinates[id] = old_x + dx, old_y + dy
                    to_remove.add(item)
            elif " between " in item:
                items = item.split(" ")
                id = items[0]
                dependency1 = items[3]
                dependency2 = items[5]

                if dependency1 in coordinates and dependency2 in coordinates:
                    coordinates[id] = midpoint(
                        coordinates[dependency1], coordinates[dependency2]
                    )
                    to_remove.add(item)
            else:
                raise ValueError(f"Unrecognized input: {item}")
        # Break out the loop if nothing can be done anymore
        if len(to_remove) > 0:
            dataset -= to_remove
        else:
            break
    if target in coordinates:
        print(f"Part1: {target} at {coordinates[target][0]},{coordinates[target][1]}")


def part2(dataset, target_name):
    coordinates = {}
    solver = z3.Solver()

    for item in dataset:
        if " at " in item:
            items = item.split()
            name = items[0]

            x, y = map(int, items[3].split(","))

            if name not in coordinates:
                coordinates[name] = (z3.Real(f"{name}_x"), z3.Real(f"{name}_y"))

            # point = coordinates[name]
            solver.add(coordinates[name][0] == x)
            solver.add(coordinates[name][1] == y)

        elif " from " in item:
            items = item.split()

            name = items[0]
            dx, dy = map(int, items[2].split(","))
            dependency = items[4]

            if name not in coordinates:
                coordinates[name] = (z3.Real(f"{name}_x"), z3.Real(f"{name}_y"))
            if dependency not in coordinates:
                coordinates[dependency] = (
                    z3.Real(f"{dependency}_x"),
                    z3.Real(f"{dependency}_y"),
                )

            solver.add(coordinates[name][0] == coordinates[dependency][0] + dx)
            solver.add(coordinates[name][1] == coordinates[dependency][1] + dy)

        elif " between " in item:
            items = item.split()

            name = items[0]
            dependency1 = items[3]
            dependency2 = items[5]

            if name not in coordinates:
                coordinates[name] = (z3.Real(f"{name}_x"), z3.Real(f"{name}_y"))

            if dependency1 not in coordinates:
                coordinates[dependency1] = (
                    z3.Real(f"{dependency1}_x"),
                    z3.Real(f"{dependency1}_y"),
                )

            if dependency2 not in coordinates:
                coordinates[dependency2] = (
                    z3.Real(f"{dependency2}_x"),
                    z3.Real(f"{dependency2}_y"),
                )

            solver.add(
                coordinates[name][0]
                == (coordinates[dependency1][0] + coordinates[dependency2][0]) / 2
            )
            solver.add(
                coordinates[name][1]
                == (coordinates[dependency1][1] + coordinates[dependency2][1]) / 2
            )
        else:
            raise ValueError(f"Unrecognized input: {item}")

    print("check:", solver.check())
    solver.check()
    model = solver.model()

    x_var, y_var = coordinates[target_name]

    print(
        f"Part2: {target_name} at {model.evaluate(x_var, model_completion=True)},{model.evaluate(y_var,model_completion=True)}"
    )


def main():
    dataset = set(item.strip() for item in open("big.txt", "r").readlines())
    part1(dataset, "SHOVEL")
    dataset = set(item.strip() for item in open("small.txt", "r").readlines())
    part2(dataset, "SHOVEL")
    dataset = set(item.strip() for item in open("big.txt", "r").readlines())
    part2(dataset, "X")


if __name__ == "__main__":
    main()
