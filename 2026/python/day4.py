#!/usr/bin/env python3

from aoc import *

def print_barcode(input: str, count: int) -> int:
    while True:
        instructions = ['?'] * count
        for i, c in enumerate(input):
            p = i % count
            if c == '?':
                continue
            if instructions[p] == '?':
                instructions[p] = c
            elif instructions[p] != c:
                count += 1
                break
        else:
            return count

def part1(input: str):
    total = 0
    for l in input.splitlines():
        letters = set(l)
        letters.discard('?')
        count = len(letters)
        if count < 2:
            total += 1
        else:
             total += print_barcode(l, count)
    return total


def part2(input: str):
    return print_barcode(''.join(input.split()), 5)


if __name__ == '__main__':
    main()
