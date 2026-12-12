import argparse
from functools import cache
from importlib.resources import files
from math import prod
from pathlib import Path
from queue import PriorityQueue

import numpy as np
from numpy.typing import NDArray

from p10.main import bfs

type Grid = NDArray[np.str_]
type Position = tuple[int, int]
type State = tuple[Position, ...]
type QueueItem = tuple[int, int, State]


def move(grid: Grid, state: State, dx: int, dy: int) -> State:
    positions: list[Position] = []

    for x, y in state:
        nx, ny = x + dx, y + dy

        if 0 <= nx < grid.shape[0] and 0 <= ny < grid.shape[1] and grid[nx, ny] != "#":
            positions.append((nx, ny))
        else:
            positions.append((x, y))

    return tuple(positions)


def find_solution(grid: Grid) -> int:
    @cache
    def distance(x: int, y: int) -> int:
        return bfs(grid, x, y)

    def heuristic(grid: Grid, positions: State) -> int:
        return max(distance(x, y) for x, y in positions)

    queue: PriorityQueue[QueueItem] = PriorityQueue()
    start: State = tuple((int(x), int(y)) for x, y in np.argwhere(grid == "@"))
    queue.put((heuristic(grid, start), 0, start))

    visited: set[State] = set()

    while not queue.empty():
        _, g, state = queue.get()

        if state in visited:
            continue

        visited.add(state)

        if all(grid[n] == "S" for n in state):
            return g

        for dx, dy in [(-1, 0), (0, -1), (1, 0), (0, 1)]:
            new_state = move(grid, state, dx, dy)

            if new_state in visited:
                continue

            queue.put((heuristic(grid, new_state) + g + 1, g + 1, new_state))

    raise ValueError("No solution")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()
    path = args.input or files("p10").joinpath("input.txt")
    regions = path.read_text().strip().split("\n\n")

    grids: list[Grid] = [
        np.array([list(line) for line in region.splitlines()]) for region in regions
    ]

    print(prod(find_solution(grid) for grid in grids))


if __name__ == "__main__":
    main()
