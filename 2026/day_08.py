# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from run_util import run_puzzle
import math

def parse_data(data):
    seed, start, length = (line.split(": ")[1] for line in data.splitlines())
    return seed, int(start), int(length)


def char_at(seed, p):
    while p >= len(seed):
        q = p - len(seed)
        N = (math.isqrt(8 * q + 1) - 1) // 2
        p = 2 * N - (q - N * (N + 1) // 2)
    return seed[p]


def password(data, offset=0):
    seed, start, length = parse_data(data)
    return "".join(char_at(seed, p) for p in range(start + offset - 1, start + offset + length - 1))


def part_a(data):
    return password(data, offset=0)


def part_b(data):
    return password(data, offset=10**14)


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