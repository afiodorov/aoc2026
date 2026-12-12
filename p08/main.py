import argparse
from importlib.resources import files
from io import StringIO
from itertools import count
from pathlib import Path


def solve(password: str, pass_start: int, pass_length: int) -> str:
    builder = StringIO(password)
    end = pass_start - 1 + pass_length

    for n in count(1):
        if builder.seek(0, 2) >= end:
            break

        builder.seek(n - 1)
        v = builder.read(n)[::-1]
        builder.seek(0, 2)
        builder.write(v)

    builder.seek(pass_start - 1)
    return builder.read(pass_length)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()

    path = args.input or files("p08").joinpath("input.txt")
    line, *rest = path.read_text().strip().split("\n")
    password = line.split(":")[1].strip()
    pass_start = int(rest[0].split(":")[1].strip())
    pass_length = int(rest[1].split(":")[1].strip())

    print(solve(password, pass_start, pass_length))


if __name__ == "__main__":
    main()
