# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from run_util import run_puzzle

def parse_data(data):
    lines = data.splitlines()
    entries = []
    for i, line in enumerate(lines):
        for j, char in enumerate(line):
            if char == '#':
                entries.append((i, j))
    return entries


def part_a(data):
    points = parse_data(data)
    count = 0
    for a, b in points:
        for c, d in points:
            s = d - b
            if c == a and s > 0 and (a + s, b) in points and (a + s, d) in points:
                count += 1
    return count


def part_b(data):
    points = parse_data(data)
    count = 0
    for a, b in points:
        for c, d in points:
            dx, dy = c - a, d - b
            if dx >= 0 and dy > 0:
                e, f = a + dy, b - dx  
                if (e, f) in points and (c + dy, d - dx) in points:
                    count += 1
    return count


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