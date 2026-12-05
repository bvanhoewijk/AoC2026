#!/usr/bin/env python3


def count_values(dataset, reverse=True):
    # Could have used Counter from collections as well:
    counter = dict()
    for item in dataset:
        if item in counter:
            counter[item] += 1
        else:
            counter[item] = 1

    # Sort counted values in dict
    sorted_by_values = dict(
        sorted(counter.items(), key=lambda item: item[1], reverse=reverse)
    )
    result = 1
    for i in range(3):
        result *= list(sorted_by_values.keys())[i]
    return result


def part1(dataset):
    print("Result part 1", count_values(dataset, True))


def part2(dataset):
    print("Result part 2", count_values(dataset, False))


def main():
    dataset = [int(item.strip()) for item in open("big.txt", "r").readlines()]
    part1(dataset)
    part2(dataset)


if __name__ == "__main__":
    main()
