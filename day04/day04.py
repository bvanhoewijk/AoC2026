#!/usr/bin/env python3


def minimum_barcode(barcode):
    # Always assume we have a repeating pattern:
    for k in range(1, len(barcode) + 1):
        remainders = {}
        for i in range(0, len(barcode)):
            char = barcode[i]
            if char == "?":
                char = ""
            # So the same characters should pop up in the modulus
            if i % k in remainders:
                remainders[i % k].add(char)
            else:
                remainders[i % k] = set(char)
        if max([len("".join(set(remainders[x]))) for x in remainders]) <= 1:
            return k


def part1():
    dataset = [item.strip() for item in open("big.txt", "r").readlines()]
    result = 0
    for item in dataset:
        result += minimum_barcode(item)
    print("Result part1:", result)  # 7973


def part2():
    dataset = [item.strip() for item in open("big.txt", "r").readlines()]
    dataset = "".join(dataset)
    result = minimum_barcode(dataset)
    print("Result part2:", result)  # 1919


def main():
    part1()
    part2()


if __name__ == "__main__":
    main()
