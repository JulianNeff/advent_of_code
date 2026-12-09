
# Copyright: https://github.com/michaelerne/adventofcode-2024/blob/main/template.py
 
from run_util import run_puzzle
 
UP, RIGHT, DOWN, LEFT = 1, 2, 4, 8
 
MOVES = {UP: (-1, 0), RIGHT: (0, 1), DOWN: (1, 0), LEFT: (0, -1)}
 
TRACES = {
    "|": UP | DOWN,
    "-": LEFT | RIGHT,
    "F": DOWN | RIGHT,
    "7": DOWN | LEFT,
    "L": UP | RIGHT,
    "J": UP | LEFT,
}
 
SHAPES = {mask: trace for trace, mask in TRACES.items()}
 
PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
 
 
class Contradiction(Exception):
    pass
 
 
def parse_data(data):
    mainboard = data.splitlines()
    tiles = {
        (i, j): tile
        for i, line in enumerate(mainboard)
        for j, tile in enumerate(line)
        if tile != "#"
    }
    edges = {
        (i, j): {
            direction: frozenset({(i, j), (i + di, j + dj)})
            for direction, (di, dj) in MOVES.items()
            if (i + di, j + dj) in tiles
        }
        for (i, j) in tiles
    }
    return tiles, edges
 
 
def connect(state, edges, edge, on, queue, loop):
    values, end, size = state
    if edge in values:
        if values[edge] != on:
            raise Contradiction
        return
    values[edge] = on
    queue.extend(edge)
    if not on or not loop:
        return
 
    a, b = edge
    end_a, end_b = end[a], end[b]
    if end_a == b:
        if size[a] != len(end):
            raise Contradiction
        return
 
    end[end_a], end[end_b] = end_b, end_a
    size[end_a] = size[end_b] = size[end_a] + size[end_b]
    shortcut = frozenset({end_a, end_b})
    if size[end_a] < len(end) and shortcut != edge and shortcut in edges[end_a].values():
        connect(state, edges, shortcut, False, queue, loop)
 
 
def deduce(state, edges, queue, loop):
    values = state[0]
    while queue:
        cell = queue.pop()
        on = sum(values.get(edge, False) for edge in edges[cell].values())
        unknown = [edge for edge in edges[cell].values() if edge not in values]
        if on > 2 or on + len(unknown) < 2:
            raise Contradiction
        if unknown and (on == 2 or on + len(unknown) == 2):
            for edge in unknown:
                connect(state, edges, edge, on < 2, queue, loop)
 
 
def setup(tiles, edges, loop):
    state = ({}, {cell: cell for cell in tiles}, {cell: 1 for cell in tiles})
    queue = []
    for cell, tile in tiles.items():
        if tile in TRACES:
            for direction, edge in edges[cell].items():
                connect(state, edges, edge, bool(TRACES[tile] & direction), queue, loop)
    deduce(state, edges, list(tiles), loop)
    return state
 
 
def pick_edge(values, edges):
    for cell_edges in edges.values():
        unknown = [edge for edge in cell_edges.values() if edge not in values]
        if unknown and sum(values.get(edge, False) for edge in cell_edges.values()) == 1:
            return unknown[0]
    for cell_edges in edges.values():
        for edge in cell_edges.values():
            if edge not in values:
                return edge
    return None
 
 
def solve(state, edges):
    stack = [state]
    while stack:
        state = stack.pop()
        edge = pick_edge(state[0], edges)
        if edge is None:
            return state
        for on in (False, True):
            branch = tuple(part.copy() for part in state)
            queue = []
            try:
                connect(branch, edges, edge, on, queue, True)
                deduce(branch, edges, queue, True)
            except Contradiction:
                continue
            stack.append(branch)
    return None
 
 
def print_time(values, edges):
    count = 0
    for (i, j), cell_edges in edges.items():
        mask = sum(direction for direction, edge in cell_edges.items() if values.get(edge))
        if mask in SHAPES:
            count += PRINT_TIMES[SHAPES[mask]] * (1 + i + j * 1000)
    return count
 
 
def part_a(data):
    tiles, edges = parse_data(data)
    values, _, _ = setup(tiles, edges, False)
    return print_time(values, edges)
 
 
def part_b(data):
    tiles, edges = parse_data(data)
    values, _, _ = solve(setup(tiles, edges, True), edges)
    return print_time(values, edges)

def main():
    examples = [
        ("""F-7
|#|
L-J
""", 50104, 50104),
("""..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
""", 1853455, 2663193)
    ]
    day = int(__file__.split('/')[-1].split('.')[0][-2:])
    run_puzzle(day, part_a, part_b, examples)


if __name__ == '__main__':
    main()