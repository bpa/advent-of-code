#!/usr/bin/env python3

from typing import Callable

from aoc import *

def b_append(n: int) -> Callable[[int], int]:
    def append(disp: int) -> int:
        new_disp = (disp * 10) + n
        if new_disp > 9999:
            return disp
        return new_disp
    return append

def b_mult(n: int) -> Callable[[int], int]:
    def mult(disp: int) -> int:
        new_disp = disp * n
        if new_disp > 9999:
            return disp
        return new_disp
    return mult

def b_div(n: int) -> Callable[[int], int]:
    def div(disp: int) -> int:
        if n == 0:
            return disp
        return disp // n
    return div

def b_replace(a: str, b: str) -> Callable[[int], int]:
    def inner(disp: int) -> int:
        digits = str(disp)
        digits = digits.replace(a, b)
        return int(digits)
    return inner

def b_octal(disp: int) -> int:
    new_dist = int(oct(disp)[2:])
    if new_dist > 9999:
        return disp
    return new_dist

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
    reachable = {0: []}
    queue = []
    for b in buttons:
        queue.append([0, b])
    while queue:
        disp, b = queue.pop(0)
        new_disp = b(disp)
        if new_disp not in reachable:
            path = reachable[disp]
            if len(path) < 3:
                reachable[new_disp] = path + [b]
                for b2 in buttons:
                    queue.append([new_disp, b2])
    return sum(reachable.keys())


def part2(input: str):
    buttons = [button(b) for b in input.split()]
    reachable = set([0])
    queue = [0]
    while queue:
        disp = queue.pop()
        for b in buttons:
            new_disp = b(disp)
            if new_disp not in reachable:
                reachable.add(new_disp)
                queue.append(new_disp)
    return sum(reachable)

if __name__ == '__main__':
    main()
