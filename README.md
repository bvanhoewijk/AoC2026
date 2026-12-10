# Advent of Code 2026

Repository for storing the code for [Advent of Code 2026](https://adventofcode.com/2026). Previous years: 

- [2025](https://github.com/bvanhoewijk/AoC2025)
- [2024](https://github.com/bvanhoewijk/AoC2024)
- [2023](https://github.com/bvanhoewijk/AoC2023)

Rules I impose on myself:
1. Code must not be generated via A.I.
2. When I get stuck for a prolonged amount of time, I can go to reddit for help for hints. But I am not allowed to copy-paste code.
3. Same goes for YouTube. 

Goal is to solve fun programming exercises to improve my coding skills.

---

Total stars: 18/24
## Day 10: ⭐
- [x] Part 1: Clean and simple BFS. Copy and modified code from another AoC: [2024 day20](https://github.com/bvanhoewijk/AoC2024/blob/main/day20/day20.py).
- [ ] Part 2:

## Day 09: ⭐
- [x] Part 1: This one took way more time than I imagined when reading the prompt. 
- [ ] Part 2: Skipping part 2.

## Day 08: ⭐⭐
- [x] Part 1: Did it the naive way by making the string. This is not going to work for Part2
- [x] Part 2: 
    - I found this one again very difficult. I used help from Reddit for this one. 
        - Length of the new string is:
        - $L_N = L_0 + \frac{N(N+1)}{2}$
            - Where $L_0$ = seed length
        - Solve for N:
            - $P = L_0 + \frac{N(N+1)}{2}$
            - $P-L_0 = \frac{N(N+1)}{2}$
            - $2(P-L_0) = N(N+1)$
            - $2(P-L_0) = N^2+N$
            - $N^2+N-2(P-L_0)=0$
            - $N=\frac{-1\pm\sqrt{1^2-4(1)(-2(P-L_0))}}{2(1)}$
            - $N=\frac{-1\pm\sqrt{1+8(P-L_0)}}{2}$
            - $\boxed{N=\frac{-1+\sqrt{1+8(P-L_0)}}{2}}$

        - $k=P-L_{N-1}$
## Day 07: ⭐⭐
- [x] Part 1: Follow the instructions and remove them from the list if they have been done.
- [x] Part 2: Plotting the data did not help. Probably need to do something with a system of equations...
    - update: z3 is tricky. Took way too much time to fix this line: 
    - `solver.add(coordinates[name][0] == (coordinates[dependency1][0] + coordinates[dependency2][0]) / 2)`
    - I don't like these kind of questions. 

## Day 06: ⭐⭐
- [x] Part 1: Trim off all the edges until the center remains
- [x] Part 2: This one was extremely difficult. My steps (with some _very_ significant help from internet):
    - 1. Make the full grid.
    - 2. Perform all transformations
    - 3. Find the vector that overlaps with the rotated version. 
    - 4. Define actual location using dx/dy.

## Day 05: ⭐⭐
- [x] Part 1: Trick is to implement the button presses correctly. After that easy peazy. 
- [x] Part 2: Break out the loop after the limit has been reached.

## Day 04: ⭐⭐
- [x] Part 1: Find matching barcodes. As they are repeating patterns, I can use the modulo to bin and find them. This one was difficult as well.
- [x] Part 2: I could use the same solution for part 1. 

## Day 03: ⭐⭐
- [x] Part 1: Iterate over all combinations of pairs of corners. 
- [x] Part 2: This one was difficult. Rotation of vectors. Was doable by making drawing it out on paper with dx/dy and vector rotation.

## Day 02: ⭐⭐
- [x] Part 1: Key thing was to calculate the distance between points. Reading is difficult in the morning.
- [x] Part 2: Maximum distance can be achieved by same positions/colors after eachother (Ex: rr. distance is 6.). So sort the list. Printing the (translated) input helped.

## Day 01: ⭐⭐
- [x] Part 1: Very simple. Counter and sort the dict.
- [x] Part 2: same
