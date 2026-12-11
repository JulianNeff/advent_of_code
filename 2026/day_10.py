# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from run_util import run_puzzle
from collections import deque
from itertools import combinations


def parse_data(data):
    regions = []
    for block in data.strip().split("\n\n"):
        grid = block.splitlines()
        robots = [(i, j) for i, line in enumerate(grid) for j, c in enumerate(line) if c == "@"]
        shelters = [(i, j) for i, line in enumerate(grid) for j, c in enumerate(line) if c == "S"]
        regions.append((grid, robots, shelters))
    return regions


def bfs(grid, start):
    distances = {start: 0}
    queue = deque([start])
    while queue:
        i, j = queue.popleft()
        for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            neighbour = (i + di, j + dj)
            if grid[i + di][j + dj] != "#" and neighbour not in distances:
                distances[neighbour] = distances[(i, j)] + 1
                queue.append(neighbour)
    return distances

        

def part_a(data):
    regions = parse_data(data)
    count = 1
    for grid, robots, shelters in regions:
        amount = 0
        for i, robot in enumerate(robots):
            distances = bfs(grid, robot)
            amount += min(distances[s] for s in shelters if s in distances)
        count *= amount
    
    return count


def build(grid, robot, shelters):
    area = bfs(grid, robot)
    cells = [shelter for shelter in shelters if shelter in area]
    index = {cell: k for k, cell in enumerate(cells)}
    parent = list(range(len(cells)))
    command = [-1] * len(cells)
    goal = [0] * len(cells)
    edges = 0
    for i, j in cells:
        for direction, (di, dj) in enumerate(((-1, 0), (1, 0), (0, -1), (0, 1))):
            neighbour = (i + di, j + dj)
            if neighbour in area:
                edges += 1
                if neighbour not in index:
                    index[neighbour] = len(cells)
                    cells.append(neighbour)
                    parent.append(index[(i, j)])
                    command.append(direction ^ 1)
                    goal.append(goal[index[(i, j)]] + 1)
    move = [
        [index.get((i + di, j + dj), k) for k, (i, j) in enumerate(cells)]
        for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1))
    ]
    tree = goal.count(0) == 1 and edges == 2 * (len(cells) - 1)
    return index[robot], move, goal, parent, command, tree


def alignment(rows, a, first, second):
    missing = []
    while a not in rows:
        missing.append(a)
        a = first[3][a]
    previous = rows[a]
    parent, command = second[3], second[4]
    for a in reversed(missing):
        row = [previous[0] + 1]
        for b in range(1, len(parent)):
            if command[b] == first[4][a]:
                row.append(1 + previous[parent[b]])
            else:
                row.append(1 + min(previous[b], row[parent[b]]))
        rows[a] = previous = row
    return previous


def estimate(state, mazes, pairs):
    bound = max(maze[2][robot] for maze, robot in zip(mazes, state))
    for x, y, rows in pairs:
        row = rows.get(state[x]) or alignment(rows, state[x], mazes[x], mazes[y])
        bound = max(bound, row[state[y]])
    return bound


def broadcast(mazes, pairs):
    start = tuple(maze[0] for maze in mazes)
    best = {start: 0}
    bound = estimate(start, mazes, pairs)
    buckets = {bound: [(0, start)]}
    while buckets:
        while buckets.get(bound):
            steps, state = buckets[bound].pop()
            if all(maze[2][robot] == 0 for maze, robot in zip(mazes, state)):
                return steps
            if steps > best[state]:
                continue
            for direction in range(4):
                neighbour = tuple(maze[1][direction][robot] for maze, robot in zip(mazes, state))
                if steps + 1 < best.get(neighbour, steps + 2):
                    best[neighbour] = steps + 1
                    buckets.setdefault(steps + 1 + estimate(neighbour, mazes, pairs), []).append((steps + 1, neighbour))
        buckets.pop(bound, None)
        bound += 1
    raise ValueError("no common broadcast")


def part_b(data):
    regions = parse_data(data)
    count = 1
    for grid, robots, shelters in regions:
        mazes = [build(grid, robot, shelters) for robot in robots]
        pairs = [
            (x, y, {0: mazes[y][2]})
            for x, y in combinations(range(len(mazes)), 2)
            if mazes[x][5] and mazes[y][5]
        ]
        count *= broadcast(mazes, pairs)
    return count


def main():
    examples = [
        ("""###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################""", 48384, 11424)
    ]
    day = int(__file__.split('/')[-1].split('.')[0][-2:])
    run_puzzle(day, part_a, part_b, examples)


if __name__ == '__main__':
    main()