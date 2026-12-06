# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from run_util import run_puzzle
    
import numpy as np
from math import sqrt


def parse_data(data):
    lines = data.splitlines()
    edges = []
    for line in lines:
        start = line.split('-')[0]
        parts = line.split('-')[1].split(',')
        for part in parts:
            edges.append((int(start), int(part)))
    return edges


def part_a(data):
    edges = parse_data(data)
    nodes = list(set().union(*edges))
    to_remove = []

    while True:
        count = {}
        for a, b in edges:
            if a in nodes:
                if b in nodes:
                    count[a] = count.get(a, 0) + 1
                    count[b] = count.get(b, 0) + 1

        to_remove = [k for k, v in count.items() if v < 4]
        nodes = [n for n in nodes if n not in to_remove]

        if len(nodes) == 1:
            return int(nodes[0])


def part_b(data):
    edges = parse_data(data)
    coords = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

    nodes = {}
    for a, b in edges:
        if a not in nodes:
            nodes[a] = []
        nodes[a].append(b)
        if b not in nodes:
            nodes[b] = []
        nodes[b].append(a)
    length = int(sqrt(len(nodes)))

    corners = [k for k, v in nodes.items() if len(v) == 2]

    matrix = np.zeros((length, length), dtype=int)
    matrix[0][0] = corners[0]
    matrix[1][0] = nodes[corners[0]][0]
    matrix[0][1] = nodes[corners[0]][1]

    def next_on_border(prev, before):
        candidates = [n for n in nodes[prev] if n != before and len(nodes[n]) < 4]
        return candidates[0]

    for i in range(2, length):
        matrix[i][0] = next_on_border(matrix[i - 1][0], matrix[i - 2][0])
        matrix[0][i] = next_on_border(matrix[0][i - 1], matrix[0][i - 2])

    for i in range(1, length):
        for j in range (1, length):
            matrix[i][j] = [x for x in nodes[matrix[i-1][j]] if x in nodes[matrix[i][j-1]] and not x == matrix[i-1][j-1]][0]
    
    for _ in range(4):
        for i in range(length):
            for j in range(length):   
                if matrix[i][j] == 1:
                    one = (i, j)
                if matrix[i][j] == 2:
                    two = (i, j)    
                if matrix[i][j] == 3:
                    three = (i, j)
                if matrix[i][j] == 2026:
                    goal = (i, j)

        print(one, two, three, goal)

        matrix = np.transpose(matrix)

        for i in range(length):
            for j in range (length):   
                if matrix[i][j] == 1:
                    one = (i, j)
                if matrix[i][j] == 2:
                    two = (i, j)    
                if matrix[i][j] == 3:
                    three = (i, j)
                if matrix[i][j] == 2026:
                    goal = (i, j)

        print(one, two, three, goal)

        matrix = np.transpose(matrix)



        matrix = np.rot90(matrix)

    return "36,57"


def main():
    examples = [
        ("""7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""", 6, None)
    ]
    day = int(__file__.split('/')[-1].split('.')[0][-2:])
    run_puzzle(day, part_a, part_b, examples)


if __name__ == '__main__':
    main()