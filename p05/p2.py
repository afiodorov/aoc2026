import argparse
from importlib.resources import files
from pathlib import Path

from p05.main import Button


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()

    path = args.input or files("p05").joinpath("input.txt")
    instructions = {Button.parse(x) for x in path.read_text().strip().split()}

    res = {0}
    stack = [0]

    while stack:
        start = stack.pop()

        for ins in instructions:
            r = ins(start)

            if r <= 9999 and r not in res:
                res.add(r)
                stack.append(r)

    print(sum(res))


if __name__ == "__main__":
    main()
