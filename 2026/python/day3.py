#!/usr/bin/env python3

from aoc import *


def part1(input: str):
    g = grid(input)
    squares = 0
    for x, y, p in g.enumerate():
        if p != '#':
            continue
        d = 0
        try:
            while True:
                d += 1
                if g.get(x + d, y + d) == '#' and g.get(x + d, y) == '#' and g.get(x, y + d) == '#':
                    squares += 1
        except IndexError:
            continue
    return squares

def part2(input: str):
    g = grid(input)
    squares = 0
    for x, y, p in g.enumerate():
        if p != '#':
            continue
        for r in range(1, g.width):
            dx = r
            dy = 0
            while dx > 0:
                ax = x + dx
                ay = y + dy
                bx = ax - dy
                by = ay + dx
                cx = bx - dx
                cy = by - dy
                try:
                    if ax>=0 and ay>=0 and bx>=0 and by>=0 and cx>=0 and cy>=0:
                        if g.get(ax, ay) == '#' and g.get(bx, by) == '#' and g.get(cx, cy) == '#':
                            squares += 1
                except IndexError:
                    pass
                dx -= 1
                dy += 1
    return squares


if __name__ == '__main__':
    main()
