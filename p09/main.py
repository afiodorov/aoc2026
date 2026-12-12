import argparse
from importlib.resources import files
from itertools import product
from pathlib import Path

import numpy as np
from numpy.typing import NDArray

SHAPES = {
    "|": {"N", "S"},
    "-": {"W", "E"},
    "F": {"S", "E"},
    "7": {"S", "W"},
    "L": {"N", "E"},
    "J": {"N", "W"},
}

DIRECTIONS = {
    "N": (-1, 0),
    "S": (1, 0),
    "W": (0, -1),
    "E": (0, 1),
}

OPPOSITE = {
    "N": "S",
    "S": "N",
    "W": "E",
    "E": "W",
}


def fill(grid: NDArray):
    keep_searching = True

    while keep_searching:
        keep_searching = False
        for i, j in product(range(grid.shape[0]), range(grid.shape[1])):
            if grid[i][j] != ".":
                continue

            required = set()
            forbidden = set()

            for direction, (di, dj) in DIRECTIONS.items():
                ni, nj = i + di, j + dj

                if not (0 <= ni < grid.shape[0] and 0 <= nj < grid.shape[1]):
                    forbidden.add(direction)
                    continue

                neighbour = grid[ni, nj]

                if neighbour == "#":
                    forbidden.add(direction)
                elif neighbour in SHAPES:
                    if OPPOSITE[direction] in SHAPES[neighbour]:
                        required.add(direction)
                    else:
                        forbidden.add(direction)

            candidates = [
                char
                for char, directions in SHAPES.items()
                if required <= directions and not (forbidden & directions)
            ]

            if len(candidates) == 1:
                keep_searching = True
                grid[i][j] = candidates[0]


def score(grid: NDArray[np.str_]) -> int:
    SCORES: dict[str, int] = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }

    return sum(
        (1 + i + 1000 * j) * SCORES.get(grid[i, j], 0)
        for i, j in np.ndindex(grid.shape)
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()
    path = args.input or files("p09").joinpath("input.txt")
    grid = np.array([list(l) for l in path.read_text().strip().split("\n")])
    fill(grid)
    print(score(grid))


if __name__ == "__main__":
    main()
