#!/usr/bin/env python3

def part1(dataset):
    seed = dataset[0].split(" ")[-1]
    pw_start = int(dataset[1].split(" ")[-1])
    pw_len = int(dataset[2].split(" ")[-1])
    # print(seed, pw_start, pw_len, sep="\n")

    N = 1
    while len(seed) < pw_start+pw_len-1:
        seed = seed + seed[N-1:N+N-1][::-1]
        N += 1

    print(N)
    print("Part 1", seed[pw_start-1:pw_start+pw_len-1])


def part2(dataset):
    pass

def main():
    dataset = [item.strip() for item in open("big.txt", "r").readlines()]
    part1(dataset)
    # part2(dataset)

if __name__ == "__main__":
    main()
