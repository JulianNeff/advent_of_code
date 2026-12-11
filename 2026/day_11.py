# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from bisect import bisect_left, bisect_right
from math import inf
from operator import itemgetter

from run_util import run_puzzle


def parse_data(data):
    instructions = []
    for line in data.splitlines():
        low, high = -inf, inf
        if " if " in line:
            line, condition = line.split(" if ")
            _, cond, bound = condition.split()
            if cond == "<":
                high = int(bound) - 1
            else:
                low = int(bound) + 1
        left, op, right = line.split(" = ")[1].split()
        sign, offset = (1, int(right)) if op == "+" else (-1, int(left))
        instructions.append((sign, offset, low, high))
    return instructions


def run(instructions, acc):
    for sign, offset, low, high in instructions:
        if low <= acc <= high:
            acc = sign * acc + offset
    return acc


def join(left, right):
    if left and right and right[0][0] <= left[-1][1] + 1:
        return left[:-1] + [(left[-1][0], right[0][1])] + right[1:]
    return left + right


def step(ranges, sign, offset, low, high):
    start, end = sorted((sign * low + offset, sign * high + offset))
    hit = ranges[bisect_left(ranges, start, key=itemgetter(1)):bisect_right(ranges, end, key=itemgetter(0))]
    if sign > 0:
        moved = [(max(lo, start) - offset, min(hi, end) - offset) for lo, hi in hit]
    else:
        moved = [(offset - min(hi, end), offset - max(lo, start)) for lo, hi in reversed(hit)]
    below = ranges[:bisect_left(ranges, low, key=itemgetter(0))]
    above = ranges[bisect_right(ranges, high, key=itemgetter(1)):]
    if below:
        below[-1] = (below[-1][0], min(below[-1][1], low - 1))
    if above:
        above[0] = (max(above[0][0], high + 1), above[0][1])
    return join(join(below, moved), above)


def part_a(data):
    return run(parse_data(data), 2026)


def part_b(data):
    ranges = [(2026, 2026)]
    for instruction in reversed(parse_data(data)):
        ranges = step(ranges, *instruction)
    return sum(hi - lo + 1 for lo, hi in ranges)


def main():
    examples = [
        ("""acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359""", 3545, 40)
    ]
    day = int(__file__.split('/')[-1].split('.')[0][-2:])
    run_puzzle(day, part_a, part_b, examples)


if __name__ == '__main__':
    main()