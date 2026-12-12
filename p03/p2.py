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

    def valid(i, j):
        return 0 <= i < s and 0 <= j < s and grid[i][j] == "#"

    num = 0
    for a in range(s):
        for b in range(1, s - a):
            d = a + b

            for i in range(s - d):
                for j in range(s - d):
                    if grid[i][j + a] == ".":
                        continue
                    if grid[i + a][j + d] == ".":
                        continue
                    if grid[i + d][j + b] == ".":
                        continue
                    if grid[i + b][j] == ".":
                        continue

                    num += 1
    print(num)


if __name__ == "__main__":
    main()
