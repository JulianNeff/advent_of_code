# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from run_util import run_puzzle
import math


def parse_data(data):
    return tuple(tok.strip("[]") for tok in data.split())


def step(value, button):
    if button.isdigit():
        return int(str(value) + button)
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        a, b = button.split("->")
        return int(str(value).replace(a, b))
    if button == "oct":
        return int(format(value, "o"))
    if button == "bksp":
        return value // 10


def reachable(buttons, presses=math.inf, limit=math.inf):
    seen = {0}
    frontier = {0}
    k = 0
    while frontier and k < presses:
        frontier = {n for v in frontier for b in buttons
                    if (n := step(v, b)) <= limit} - seen
        seen |= frontier
        k += 1
    return seen


def part_a(data):
    return sum(reachable(parse_data(data), presses=3))


def part_b(data):
    return sum(reachable(parse_data(data), limit=9999))


def main():
    examples = [
        ("""[9] [*9] [/2] [1->9] [oct] [bksp]""", 4268, 35332647)
    ]
    day = int(__file__.split('/')[-1].split('.')[0][-2:])
    run_puzzle(day, part_a, part_b, examples)


if __name__ == '__main__':
    main()