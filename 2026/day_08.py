# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from run_util import run_puzzle
import math

def parse_data(data):
    return [line.split(": ")[1] for line in data.splitlines()]


def char_at(seed, p):
    while p >= len(seed):
        q = p - len(seed)
        N = (math.isqrt(8 * q + 1) - 1) // 2
        p = 2 * N - (q - N * (N + 1) // 2)
    return seed[p]


def get_substring(data, part_b):
    seed, start, length = parse_data(data)
    start, length = int(start), int(length)
    start += 100000000000000 if part_b else 0

    return "".join(char_at(seed, p) for p in range(start - 1, start + length - 1))


def part_a(data):
    return get_substring(data, part_b=False)



def part_b(data):
    return get_substring(data, part_b=True)


def main():
    examples = [
        ("""Seed: abcde
Password start: 60
Password length: 8""", "dceacbed", "edebcaac")
    ]
    day = int(__file__.split('/')[-1].split('.')[0][-2:])
    run_puzzle(day, part_a, part_b, examples)


if __name__ == '__main__':
    main()