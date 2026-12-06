from collections import defaultdict
from math.integer import isqrt

import numpy as np

with open("./2026/resources/6.txt") as f:
    lines = f.read().splitlines()


def create_grid() -> np.ndarray:
    connections = defaultdict[int, set[int]](set)
    for line in lines:
        left, right = line.split("-")
        left_int = int(left)
        right_int = list(map(int, right.split(",")))
        connections[left_int].update(right_int)
        for r in right_int:
            connections[r].add(left_int)

    corners = {k for k, v in connections.items() if len(v) == 2}
    edges = {k for k, v in connections.items() if len(v) == 3}

    size = isqrt(len(connections))
    grid = np.zeros((size, size), int)

    grid[0, 0] = corners.pop()
    grid[0, 1], grid[1, 0] = connections[grid[0, 0]]
    for i in range(2, size - 1):
        grid[0, i] = (connections[grid[0, i - 1]] - {grid[0, i - 2]} & edges).pop()
        grid[i, 0] = (connections[grid[i - 1, 0]] - {grid[i - 2, 0]} & edges).pop()
    grid[0, -1] = (connections[grid[0, -2]] & corners).pop()
    grid[-1, 0] = (connections[grid[-2, 0]] & corners).pop()
    for i in range(1, size):
        for j in range(1, size):
            grid[i, j] = (connections[grid[i, j - 1]] & connections[grid[i - 1, j]] - {grid[i - 1, j - 1]}).pop()

    return grid


def part_1() -> None:
    grid = create_grid()
    print(grid.ravel()[grid.size // 2])


def part_2() -> None:
    grid = create_grid()
    id_1_row, id_1_col = np.unravel_index((grid == 1).argmax(), grid.shape)
    id_2_row, id_2_col = np.unravel_index((grid == 2).argmax(), grid.shape)

    # need -18, +29
    if abs(id_2_row - id_1_row) == 29:
        grid = np.rot90(grid)
        id_1_row, id_1_col = np.unravel_index((grid == 1).argmax(), grid.shape)
        id_2_row, id_2_col = np.unravel_index((grid == 2).argmax(), grid.shape)
    if id_2_row - id_1_row > 0:  # need -18
        grid = np.flipud(grid)
        id_1_row = grid.shape[0] - id_1_row - 1
    if id_2_col - id_1_col < 0:  # need +29
        grid = np.fliplr(grid)
        id_1_col = grid.shape[1] - id_1_col - 1

    id_2026_row, id_2026_col = np.unravel_index((grid == 2026).argmax(), grid.shape)
    print(f"{id_2026_row + 47 - id_1_row},{id_2026_col + 30 - id_1_col}")
