#!/usr/bin/env python3

from aoc import *

waypoints = 'roygbv'
size = len(waypoints)

def part1(input: str):
    distance = 0
    pos=0
    try:
        for c in input:
            next = waypoints.index(c)
            if next > pos:
                distance += next - pos
            else:
                distance += size + next - pos
            pos = next
    except ValueError:
        pass
    return distance


def part2(input: str):
    distance = 0
    pos = 0
    count = {c: 0 for c in waypoints}
    try:
        for c in input:
            count[c] += 1
    except KeyError:
        pass
    for i, c in enumerate('rvbgyo'):
        steps = count[c]
        if steps:
            distance += steps * size + pos - i
            pos = i
    return distance

if __name__ == '__main__':
    main()
