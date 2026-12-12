import argparse
from importlib.resources import files
from pathlib import Path

import numpy as np

from p07.main import Kind, Location


def resolve(locations, start) -> tuple[int, int]:
    names = set()

    for loc in locations:
        names.add(loc.name)
        names.update(loc.between or ())
        if loc.relative_to is not None:
            names.add(loc.relative_to)

    loc_map = {name: i for i, name in enumerate(sorted(names))}
    M = np.zeros((len(locations), len(loc_map)))
    P = np.zeros((len(locations), 2))

    for i, loc in enumerate(locations):
        match loc.kind:
            case Kind.AT:
                M[i, loc_map[loc.name]] = 1
                P[i] = loc.at
            case Kind.BETWEEN:
                x, y = loc.between
                M[i, loc_map[loc.name]] += 2
                M[i, loc_map[x]] -= 1
                M[i, loc_map[y]] -= 1
                P[i] = [0, 0]
            case Kind.OFFSET:
                M[i, loc_map[loc.name]] += 1
                M[i, loc_map[loc.relative_to]] -= 1
                P[i] = loc.offset

    Q, _, _, _ = np.linalg.lstsq(M, P, rcond=None)
    a, b = Q[loc_map[start]]
    return (round(a), round(b))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()

    path = args.input or files("p07").joinpath("input.txt")
    locations = [Location.parse(line) for line in path.read_text().strip().splitlines()]

    print(",".join(str(x) for x in resolve(locations, "X")))


if __name__ == "__main__":
    main()
