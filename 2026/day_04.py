# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from run_util import run_puzzle

def count_instructions(line):
    count = 0
    for i in range(len(line)):
        table = list(line[0:i + 1])
        ok = True
        for j, c in enumerate(line[i + 1:]):
            if c == "?":
                continue
            if "?" == table[j % (i+1)]:
                table[j % (i+1)] = c
                continue
            if not c == table[j % (i+1)]:
                ok = False
                break
        if ok:
            count += i+1
            break
            
    return count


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