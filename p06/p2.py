import argparse
from importlib.resources import files
from itertools import product
from pathlib import Path

from p06.main import distances, parse_graph


def locate(graph, fixed, target):
    corners = [node for node, neighbours in graph.items() if len(neighbours) == 2]

    origin, (x0, y0) = next(iter(fixed.items()))
    ds = {node: distances(graph, node) for node in fixed}

    # Map each corner's distance signature to its ID.
    signatures = {
        tuple(ds[node][corner] - ds[origin][corner] for node in fixed): corner
        for corner in corners
    }

    # Identify the corners using the known displacements.
    oriented = {}
    for sx, sy in product((-1, 1), repeat=2):
        signature = tuple(sx * (x - x0) + sy * (y - y0) for x, y in fixed.values())
        oriented[sx, sy] = signatures[signature]

    assert len(set(oriented.values())) == 4, "Ambiguous orientation"

    bottom_left = oriented[1, 1]
    bottom_right = oriented[-1, 1]

    dt = distances(graph, target)

    a = dt[bottom_left] - ds[origin][bottom_left]
    b = dt[bottom_right] - ds[origin][bottom_right]

    dx = (a - b) // 2
    dy = (a + b) // 2

    return x0 + dx, y0 + dy


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()

    path = args.input or files("p06").joinpath("input.txt")
    graph = parse_graph(path)

    fixed = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    print(",".join(str(x) for x in locate(graph, fixed, 2026)))


if __name__ == "__main__":
    main()
