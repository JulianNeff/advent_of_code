# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from run_util import run_puzzle

def count_instructions(line):
    for p in range(1, len(line) + 1):
        if fits(line, p):
            return p
    return 0


def fits(line, p):
    table = list(line[:p])
    for pos in range(p, len(line)):
        c, k = line[pos], pos % p
        if c == "?":
            continue

        if table[k] == "?": 
            table[k] = c
        elif table[k] != c:
            return False
    return True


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