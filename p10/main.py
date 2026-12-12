import argparse
from collections import deque
from importlib.resources import files
from math import prod
from pathlib import Path

import numpy as np
from numpy.typing import NDArray


def neighbors(grid: NDArray, x, y):
    for dx, dy in [(-1, 0), (0, -1), (1, 0), (0, 1)]:
        nx, ny = x + dx, y + dy
        if not ((0 <= nx < grid.shape[0]) and (0 <= ny < grid.shape[1])):
            continue
        if grid[nx, ny] != "#":
            yield nx, ny


def bfs(grid: NDArray, startx: int, starty: int) -> int:
    visited = {(startx, starty)}
    queue = deque([(startx, starty, 0)])

    while queue:
        x, y, d = queue.popleft()

        if grid[x, y] == "S":
            return d

        for n in neighbors(grid, x, y):
            if n not in visited:
                visited.add(n)
                queue.append((*n, d + 1))

    raise ValueError("No shelter reachable")


def find_paths(grid: NDArray):
    return sum(bfs(grid, x, y) for x, y in np.argwhere(grid == "@"))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()
    path = args.input or files("p10").joinpath("input.txt")
    regions = path.read_text().strip().split("\n\n")

    grids = [
        np.array([list(line) for line in region.splitlines()]) for region in regions
    ]

    print(prod(find_paths(grid) for grid in grids))


if __name__ == "__main__":
    main()
