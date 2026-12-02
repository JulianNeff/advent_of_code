# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from run_util import run_puzzle

def parse_data(data):
    return [char for char in data.strip()]


def part_a(data):
    data = parse_data(data)
    current = 'r'
    positions = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    distance = 0
    for char in data:
        distance += ((positions[char] - positions[current] + 5) % 6) + 1
        current = char
    return distance


def part_b(data):
    data = parse_data(data)
    current = 'r'
    positions = {'r': 0, 'v': 0, 'b': 0, 'g': 0, 'y': 0, 'o': 0}
    for char in data:
        positions[char] += 1
    
    count = 1
    zeros = 0
    for position in positions.values():
        if position > 0:
            count += position * 6 - 1
            zeros = 0
        else:
            count -= 1
            zeros += 1
    
    return count + zeros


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