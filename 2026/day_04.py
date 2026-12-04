# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from run_util import run_puzzle

def fits(line, p):
    return all(len(set(line[r::p]) - {"?"}) <= 1 for r in range(p))


def count_instructions(line):
    return next((p for p in range(1, len(line) + 1) if fits(line, p)), 0)


def part_a(data):
    return sum(count_instructions(line) for line in data.splitlines())


def part_b(data):
    return count_instructions("".join(data.splitlines()))


def main():
    examples = [
        ("""rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???""", 16, None),
("""rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r""", None, 16)        
    ]
    day = int(__file__.split('/')[-1].split('.')[0][-2:])
    run_puzzle(day, part_a, part_b, examples)


if __name__ == '__main__':
    main()