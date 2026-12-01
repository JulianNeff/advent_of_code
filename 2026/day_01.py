# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from run_util import run_puzzle

def parse_data(data):
    return [x for x in data.splitlines() if x]


def part_a(data):
    data = parse_data(data)
    values = {}
    for i in range(len(data)):
        if data[i] not in values:
            values[data[i]] = 1
        else:
            values[data[i]] += 1

    most_common = sorted(values.items(), key=lambda x: x[1], reverse=True)[:3]
    i = 1
    for k, v in most_common:
        i *= int(k)

    return i

def part_b(data):
    data = parse_data(data)
    values = {}
    for i in range(len(data)):
        if data[i] not in values:
            values[data[i]] = 1
        else:
            values[data[i]] += 1

    least_common = sorted(values.items(), key=lambda x: x[1])[:3]
    i = 1
    for k, v in least_common:
        i *= int(k)

    return i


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