# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from run_util import run_puzzle
from itertools import pairwise

COLORS = 'roygbv'
INDEX = {c: i for i, c in enumerate(COLORS)}
START = 'r'


def parse_data(data):
    return data.strip()


def part_a(data):
    path = START + parse_data(data)
    return sum((INDEX[b] - INDEX[a] - 1) % len(COLORS) + 1 for a, b in pairwise(path))


def part_b(data):
    data = parse_data(data)
    furthest_back = max((INDEX[START] - INDEX[c]) % len(COLORS) for c in data)
    return len(COLORS) * len(data) - furthest_back


def main():
    examples = [
        ("""roygbv""", 11, None),
        ("""vbgyor""", 30, None),
        ("""vvvvvv""", 35, None),
        ("""rybryb""", None, 32),
        ("""vrvbvg""", None, 33),
        ("""groovyyoyo""", None, 55),
        ("""roygbvroygbvroygbv""", None, 103)
        
    ]
    day = int(__file__.split('/')[-1].split('.')[0][-2:])
    run_puzzle(day, part_a, part_b, examples)


if __name__ == '__main__':
    main()