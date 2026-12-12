import argparse
from importlib.resources import files
from itertools import cycle
from pathlib import Path

from p02.common import IndexedIterator


def read_program(default_package: str = "p02") -> str:
    """Program comes from a file path, a literal string, or input.txt."""
    parser = argparse.ArgumentParser()
    parser.add_argument("program", nargs="?", help="input file or literal program")
    args = parser.parse_args()

    if args.program is None:
        return files(default_package).joinpath("input.txt").read_text().strip()

    path = Path(args.program)
    return path.read_text().strip() if path.is_file() else args.program


def solve(program: str) -> int:
    s = IndexedIterator(cycle("roygbv"))

    i = 0
    for x in program:
        # Always move at least one waypoint: "r" from red is a distance of 6.
        i += 1
        while s[i] != x:
            i += 1

    return i


def main():
    print(solve(read_program()))


if __name__ == "__main__":
    main()
