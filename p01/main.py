import argparse
from collections import Counter
from importlib.resources import files
from math import prod
from pathlib import Path


def solve(text: str, least: bool = False) -> int:
    ranked = Counter(int(x) for x in text.split()).most_common()
    return prod(x for x, _ in (ranked[-3:] if least else ranked[:3]))


def main(least: bool = False):
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()

    path = args.input or files("p01").joinpath("input.txt")
    print(solve(path.read_text(), least))


if __name__ == "__main__":
    main()
