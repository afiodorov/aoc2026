import argparse
from importlib.resources import files
from math import ceil, sqrt
from pathlib import Path


def find_step(m: int, i: int) -> int:
    if i < m:
        return 0

    l = i - m + 1
    return ceil((sqrt(1 + 8 * l) - 1) / 2)


def find_char(password: str, i: int) -> str:
    m = len(password)

    while i >= m:
        n = find_step(m, i)
        new_len = m + n * (n + 1) // 2
        i = new_len - i + n - 2

    return password[i]


def solve(password: str, pass_start: int, pass_length: int) -> str:
    start = pass_start - 1
    return "".join(find_char(password, i) for i in range(start, start + pass_length))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()

    path = args.input or files("p08").joinpath("input.txt")
    line, *rest = path.read_text().strip().split("\n")
    password = line.split(":")[1].strip()
    pass_start = int(rest[0].split(":")[1].strip())
    pass_length = int(rest[1].split(":")[1].strip())

    print(solve(password, pass_start + 100000000000000, pass_length))


if __name__ == "__main__":
    main()
