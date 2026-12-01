# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from collections import Counter
from functools import cache
from heapq import nlargest, nsmallest
from math import prod

from run_util import run_puzzle


@cache
def parse_data(data):
    return Counter(data.split())


def part_a(data):
    counts = parse_data(data)
    most_common = nlargest(3, counts, key=counts.get)
    return prod(int(number) for number in most_common)


def part_b(data):
    counts = parse_data(data)
    least_common = nsmallest(3, counts, key=counts.get)
    return prod(int(number) for number in least_common)


def main():
    examples = [
        ("""57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""", 186276, 193050)
    ]
    day = int(__file__.split('/')[-1].split('.')[0][-2:])
    run_puzzle(day, part_a, part_b, examples)


if __name__ == '__main__':
    main()