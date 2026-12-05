#!/usr/bin/env python3

from doctest import debug
from typing import Callable

from aoc import *

def b_append(n: int) -> Callable[[int], int]:
    return lambda disp: disp * 10 + n 

def b_mult(n: int) -> Callable[[int], int]:
    return lambda disp: disp * n

def b_div(n: int) -> Callable[[int], int]:
    return lambda disp: disp // n if n != 0 else disp

def b_replace(a: str, b: str) -> Callable[[int], int]:
    return lambda disp: int(str(disp).replace(a, b))

def b_octal(disp: int) -> int:
    return int(oct(disp)[2:])

def b_bksp(disp: int) -> int:
    return disp // 10

def button(b: str) -> Callable[[int], int]:
    if b[1] == 'o':
        return b_octal
    elif b[1] == 'b':
        return b_bksp
    elif b[1] == '*':
        return b_mult(int(b[2]))
    elif b[1] == '/':
        return b_div(int(b[2]))
    elif b[2] == '-':
        return b_replace(b[1], b[4])
    elif b[1].isdigit():
        return b_append(int(b[1]))
    else:
        raise ValueError(f'Unknown button: {b}')

def part1(input: str):
    buttons = [button(b) for b in input.split()]
    reachable = set([0])
    queue = [(0,0)]
    while queue:
        disp, depth = queue.pop(0)
        if depth >= 3:
            continue
        for b in buttons:
            new_disp = b(disp)
            if new_disp not in reachable:
                reachable.add(new_disp)
                queue.append((new_disp, depth + 1))
    return sum(reachable)

def part2(input: str):
    buttons = [button(b) for b in input.split()]
    reachable = set([0])
    queue = [0]
    while queue:
        disp = queue.pop()
        for b in buttons:
            new_disp = b(disp)
            if new_disp < 10000 and new_disp not in reachable:
                reachable.add(new_disp)
                queue.append(new_disp)
    return sum(reachable)

if __name__ == '__main__':
    main()
