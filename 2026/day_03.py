# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from run_util import run_puzzle

def parse_data(data):
    lines = data.splitlines()
    h, w = len(lines), max(map(len, lines))
    stride = 2 * w
    grid = 0
    for i, line in enumerate(lines):
        row = int(''.join('1' if char == '#' else '0' for char in reversed(line)) or '0', 2)
        grid |= row << (i * stride)
    return grid, min(h, w), stride


def count_squares(grid, stride, vectors):
    count = 0
    for dx, dy in vectors:
        c = dx * stride + dy
        e = dy * stride - dx
        count += (grid & (grid >> c) & (grid >> e) & (grid >> (c + e))).bit_count()
    return count


def part_a(data):
    grid, size, stride = parse_data(data)
    return count_squares(grid, stride, ((0, s) for s in range(1, size)))


def part_b(data):
    grid, size, stride = parse_data(data)
    return count_squares(grid, stride, ((dx, dy) for dy in range(1, size) for dx in range(size - dy)))


def main():
    examples = [
        ("""#...#
.....
.....
.....
#...#""", 1, 1),
("""....#..
.......
#......
.......
......#
.......
..#....
""", 0, 1),
("""..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""", 0, 6)
    ]
    day = int(__file__.split('/')[-1].split('.')[0][-2:])
    run_puzzle(day, part_a, part_b, examples)


if __name__ == '__main__':
    main()