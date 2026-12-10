# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py

from run_util import run_puzzle
from collections import deque
import heapq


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


def shelter_distances(grid, area, shelters):
    tables = [bfs(grid, shelter) for shelter in shelters if shelter in area]
    return {cell: min(table[cell] for table in tables) for cell in area}


def part_b(data):
    regions = parse_data(data)
    count = 1
    for grid, robots, shelters in regions:
        areas = [bfs(grid, robot) for robot in robots]
        goals = [shelter_distances(grid, area, shelters) for area in areas]
        moves = [
            {
                (i, j): [(i + di, j + dj) if grid[i + di][j + dj] != "#" else (i, j) for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1))]
                for i, j in area
            }
            for area in areas
        ]
        start = tuple(robots)
        best = {start: 0}
        heap = [(max(goal[robot] for goal, robot in zip(goals, start)), 0, start)]
        while heap:
            _, steps, state = heapq.heappop(heap)
            if all(goal[robot] == 0 for goal, robot in zip(goals, state)):
                count *= steps
                break
            if steps > best[state]:
                continue
            for direction in range(4):
                neighbour = tuple(move[robot][direction] for move, robot in zip(moves, state))
                if steps + 1 < best.get(neighbour, steps + 2):
                    best[neighbour] = steps + 1
                    estimate = max(goal[robot] for goal, robot in zip(goals, neighbour))
                    heapq.heappush(heap, (steps + 1 + estimate, steps + 1, neighbour))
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