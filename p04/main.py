import argparse
from importlib.resources import files
from pathlib import Path


def count(line: str) -> int:
    for n in range(1, len(line) + 1):
        pattern = {i: set("roygbv") for i in range(n)}
        for i, x in enumerate(line):
            if x == "?":
                continue
            pattern[i % n] &= {x}
            if not pattern[i % n]:
                break
        else:
            return n

    raise ValueError("shouldn't happen")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()

    path = args.input or files("p04").joinpath("input.txt")
    lines = [x for x in path.read_text().strip().split()]

    print(sum(count(l) for l in lines))


if __name__ == "__main__":
    main()
