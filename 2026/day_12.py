# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from run_util import run_puzzle

import heapq
import re
from collections import deque
from functools import cache

STEPS = ((-1, 0), (0, 1), (1, 0), (0, -1))
INF = float("inf")


def parse_data(data):
    rooms = {}
    for name, body in re.findall(r'Room "(.)":\n\n(.*?)(?=\n\n\n|\Z)', data.strip(), re.S):
        recursive, mundane = body.strip().split("\n\n")
        rooms[name] = recursive.split(), mundane.split()
    return rooms


def edge(side, i, n):
    return ((0, i), (i, n - 1), (n - 1, i), (i, 0))[side]


def room_table(room):
    n = len(room)
    doors = [edge(side, n // 2, n) for side in range(4)]
    table = []
    for start in doors:
        dist = {start: 0}
        queue = deque([start])
        while queue:
            r, c = queue.popleft()
            for dr, dc in STEPS:
                p = (r + dr, c + dc)
                if 0 <= p[0] < n and 0 <= p[1] < n and room[p[0]][p[1]] == "." and p not in dist:
                    dist[p] = dist[(r, c)] + 1
                    queue.append(p)
        table.append([dist.get(door, INF) for door in doors])
    return table


def crossings(side, sub, n):
    dist = {(*edge(side, i, n), side): 0 for i in range(n)}
    queue = [(0, *key) for key in dist]
    heapq.heapify(queue)
    while queue:
        d, r, c, s = heapq.heappop(queue)
        if d > dist[(r, c, s)]:
            continue
        moves = [((r, c, b), d + cost) for b, cost in enumerate(sub(r, c)[s]) if b != s]
        nr, nc = r + STEPS[s][0], c + STEPS[s][1]
        if 0 <= nr < n and 0 <= nc < n:
            moves.append(((nr, nc, (s + 2) % 4), d + 1))
        for key, nd in moves:
            if nd < dist.get(key, INF):
                dist[key] = nd
                heapq.heappush(queue, (nd, *key))
    return [min(dist.get((*edge(b, i, n), b), INF) for i in range(n)) for b in range(4)]


def block_tables(rooms):
    @cache
    def table(name, level):
        if level == 0:
            return room_table(rooms[name][1])
        grid = rooms[name][0]
        return [crossings(side, lambda r, c: table(grid[r][c], level - 1), len(grid)) for side in range(4)]
    return table


def part_a(data):
    return block_tables(parse_data(data))("T", 9)[3][1]

def part_b(data):
    data = parse_data(data)
    return None


def main():
    examples = [
        ("""Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##""", 19472200, None)
    ]
    day = int(__file__.split('/')[-1].split('.')[0][-2:])
    run_puzzle(day, part_a, part_b, examples)


if __name__ == '__main__':
    main()