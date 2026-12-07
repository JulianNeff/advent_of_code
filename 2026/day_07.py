# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from run_util import run_puzzle
from fractions import Fraction


def parse_data(data):
    at, links, mids = {}, [], []
    for line in data.splitlines():
        light, rest = line.split(" is ")
        if rest.startswith("at "):
            at[light] = tuple(map(int, rest[3:].split(",")))
        elif " from " in rest:
            offset, ref = rest.split(" from ")
            links.append((light, ref, *map(int, offset.split(","))))
        else:
            mids.append((light, *rest[8:].split(" and ")))
    return at, links, mids


def find(parent, n):
    p, dx, dy = parent.get(n, (n, 0, 0))
    if p == n:
        return n, 0, 0
    r, rx, ry = find(parent, p)
    parent[n] = (r, dx + rx, dy + ry)
    return parent[n]


def equations(data):
    at, links, mids = parse_data(data)
    parent = {}
    for light, ref, dx, dy in links:
        (a, ax, ay), (b, bx, by) = find(parent, light), find(parent, ref)
        if a != b:
            parent[a] = (b, bx + dx - ax, by + dy - ay)
    eqs = []
    for light, (x, y) in at.items():
        r, ox, oy = find(parent, light)
        eqs.append(({r: 1}, x - ox, y - oy))
    for lights in mids:
        row, cx, cy = {}, 0, 0
        for n, k in zip(lights, (2, -1, -1)):
            r, ox, oy = find(parent, n)
            row[r] = row.get(r, 0) + k
            cx, cy = cx - k * ox, cy - k * oy
        eqs.append((row, cx, cy))
    return parent, eqs


def substitute(eq, v, pivot):
    row, cx, cy = eq
    k = row.pop(v)
    prow, px, py = pivot
    for w, kw in prow.items():
        row[w] = row.get(w, 0) - k * kw
    return {w: c for w, c in row.items() if c}, cx - k * px, cy - k * py


def solve(eqs):
    pivots = {}
    for row, cx, cy in eqs:
        eq = (dict(row), Fraction(cx), Fraction(cy))
        for v in [v for v in row if v in pivots]:
            eq = substitute(eq, v, pivots[v])
        row, cx, cy = eq
        if row:
            v, k = row.popitem()
            pivot = ({w: Fraction(c) / k for w, c in row.items()}, cx / k, cy / k)
            pivots = {u: substitute(p, v, pivot) if v in p[0] else p for u, p in pivots.items()}
            pivots[v] = pivot
    return pivots


def locate(data, target):
    parent, eqs = equations(data)
    r, ox, oy = find(parent, target)
    row, x, y = solve(eqs).get(r, ({r: 1}, 0, 0))
    if row:
        raise ValueError(f"{target} is not determined")
    return f"{x + ox},{y + oy}"


def part_a(data):
    return locate(data, "SHOVEL")


def part_b(data):
    return locate(data, "X")


def main():
    examples = [
        ("""A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B""", "10185,13797", None)
    ]
    day = int(__file__.split('/')[-1].split('.')[0][-2:])
    run_puzzle(day, part_a, part_b, examples)


if __name__ == '__main__':
    main()
