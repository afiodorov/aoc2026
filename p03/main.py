import argparse
from importlib.resources import files
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()

    path = args.input or files("p03").joinpath("input.txt")
    grid = [list(x) for x in path.read_text().strip().split()]
    s = len(grid)

    num = 0
    for d in range(1, s):
        for i in range(s - d):
            for j in range(s - d):
                if all(
                    grid[x][y] == "#"
                    for x, y in (
                        (i, j),
                        (i + d, j),
                        (i, j + d),
                        (i + d, j + d),
                    )
                ):
                    num += 1
    print(num)


if __name__ == "__main__":
    main()
