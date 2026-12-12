import argparse
from importlib.resources import files
from pathlib import Path

from p04.main import count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()

    path = args.input or files("p04").joinpath("input.txt")
    print(count("".join(path.read_text().split())))


if __name__ == "__main__":
    main()
