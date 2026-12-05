#!/usr/bin/env python3

def part1(buttons):
    operations = buttons.split(" ")

    # Pressing buttons three times:
    outputs = set()
    outputs.add(0)
    for _ in range(3):
        for input in outputs.copy():
            for x in operations:
                outputs.add(do_operation(input, x))
    print("Part1 ", sum(outputs))


def do_operation(displayed, op=""):
    if op == "[9]":
        if displayed == 0:
            return 9
        return int(str(displayed) + "9")
    if op == "[6]":
        if displayed == 0:
            return 6
        return int(str(displayed) + "6")
    if op == "[7]":
        if displayed == 0:
            return 7
        return int(str(displayed) + "7")
    if op == "[*5]":
        return displayed * 5
    if op == "[*9]":
        return displayed * 9
    if op == "[*6]":
        return displayed * 6
    if op == "[/3]":
        return displayed // 3
    if op == "[/2]":
        return displayed // 2
    if op == "[1->9]":
        return int(str(displayed).replace(str("1"), str("9")))
    if op == "[0->9]":
        return int(str(displayed).replace(str("0"), str("9")))
    if op == "[oct]":
        return int(str(oct(displayed))[2:])
    if op == "[bksp]":
        if len(str(displayed)) == 1:
            return 0
        return int(str(displayed)[:-1])

def part2(buttons):
    operations = buttons.split(" ")

    # Pressing buttons k times:
    outputs = set()
    outputs.add(0)

    previous = 0
    for k in range(1000):
        # If number of new inputs does not change we reached the limit:
        if previous == len(outputs):
            print(f"\nMax {k} button presses")
            break
        # Record outputs
        previous = len(outputs)
        for input in outputs.copy():
            for x in operations:
                res = do_operation(input, x)
                if len(str(res)) < 5: 
                    outputs.add(res)
    print("Part 2 ", sum(outputs))    

def main():
    # Small input
    buttons = open("small.txt", "r").readlines()[0]
    # Big input
    buttons = open("big.txt", "r").readlines()[0]
    part1(buttons)
    part2(buttons)



if __name__ == "__main__":
    main()
