#!/usr/bin/env python3
import math


def part1(dataset):
    seed = dataset[0].split(" ")[-1]
    pw_start = int(dataset[1].split(" ")[-1])
    pw_len = int(dataset[2].split(" ")[-1])
    # print(seed, pw_start, pw_len, sep="\n")

    N = 1
    while len(seed) < pw_start + pw_len - 1:
        seed = seed + seed[N - 1 : N + N - 1][::-1]
        N += 1

    print(N)
    print("Part 1", seed[pw_start - 1 : pw_start + pw_len - 1])


def get_character(seed: str, position: int) -> str:
    """Return character at a 1-based position without generating the string."""
    length = len(seed)

    while position > length:
        # Find the step that created this position
        x = position - length
        n = (-1 + math.isqrt(1 + 8 * x)) // 2

        # # Round up if necessary
        if n * (n + 1) // 2 < x:
            n += 1

        # Length before step n
        previous_length = length + n * (n - 1) // 2

        # Position within the appended section
        k = position - previous_length

        # Map backwards
        position = 2 * n - k

    return seed[position - 1]


def part2(dataset):
    seed = dataset[0].split(" ")[-1]
    pw_start = int(dataset[1].split(" ")[-1])
    pw_len = int(dataset[2].split(" ")[-1])

    result = ""
    for i in range(pw_len):
        result += get_character(seed, pw_start + 100000000000000 + i)
    print("Part 1", result)


def main():
    dataset = [item.strip() for item in open("big.txt", "r").readlines()]
    part1(dataset)
    part2(dataset)


if __name__ == "__main__":
    main()
