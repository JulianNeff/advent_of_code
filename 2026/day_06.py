# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from collections import defaultdict
from math import isqrt

import numpy as np

from run_util import run_puzzle

PUZZLE = ({1: (47, 30), 2: (29, 59), 3: (56, 35)}, 2026)
EXAMPLE = ({1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7)


def parse_data(data):
    """{light: set of lights it's wired to}, filled from both ends of every wire."""
    neighbours = defaultdict(set)
    for line in data.splitlines():
        light, others = line.split('-')
        for other in others.split(','):
            neighbours[int(light)].add(int(other))
            neighbours[int(other)].add(int(light))
    return neighbours


def part_a(data):
    neighbours = parse_data(data)
    alive = set(neighbours)
    while len(alive) > 1:
        alive = {n for n in alive if len(neighbours[n] & alive) == 4}
    return alive.pop()


def build_grid(neighbours):
    size = isqrt(len(neighbours))
    grid = np.zeros((size, size), dtype=int)

    corner = next(n for n, ns in neighbours.items() if len(ns) == 2)
    grid[0, 0] = corner
    grid[1, 0], grid[0, 1] = neighbours[corner]

    def next_on_border(prev, before):
        (light,) = (n for n in neighbours[prev] if n != before and len(neighbours[n]) < 4)
        return light

    for i in range(2, size):
        grid[i, 0] = next_on_border(grid[i - 1, 0], grid[i - 2, 0])
        grid[0, i] = next_on_border(grid[0, i - 1], grid[0, i - 2])

    for i in range(1, size):
        for j in range(1, size):
            (light,) = (neighbours[grid[i - 1, j]] & neighbours[grid[i, j - 1]]) - {grid[i - 1, j - 1]}
            grid[i, j] = light

    return grid


def orientations(grid):
    for k in range(4):
        rotated = np.rot90(grid, k)
        yield rotated
        yield rotated.T


def locate(grid, anchors, target):
    first, (fx, fy) = next(iter(anchors.items()))
    for oriented in orientations(grid):
        position = {int(light): xy for xy, light in np.ndenumerate(oriented)}
        dx, dy = fx - position[first][0], fy - position[first][1]
        if all(position[light] == (x - dx, y - dy) for light, (x, y) in anchors.items()):
            x, y = position[target]
            return f"{x + dx},{y + dy}"


def part_b(data):
    neighbours = parse_data(data)
    anchors, target = PUZZLE if PUZZLE[1] in neighbours else EXAMPLE
    return locate(build_grid(neighbours), anchors, target)


def main():
    examples = [
        ("""7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""", 6, "12,22")
    ]
    day = int(__file__.split('/')[-1].split('.')[0][-2:])
    run_puzzle(day, part_a, part_b, examples)


if __name__ == '__main__':
    main()
