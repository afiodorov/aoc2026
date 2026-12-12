import argparse
from collections.abc import Iterable
from enum import Enum, auto
from importlib.resources import files
from pathlib import Path

import numpy as np
from numpy.typing import NDArray

from p09.main import DIRECTIONS, OPPOSITE, SHAPES, fill, score

type Tile = tuple[int, int]
type Edges = dict[tuple[Tile, Tile], State]
type Edge = tuple[Tile, Tile]


class UnionFind:
    def __init__(self, tiles: Iterable[Tile]):
        self.parent: dict[Tile, Tile] = {tile: tile for tile in tiles}
        self.size: dict[Tile, int] = {tile: 1 for tile in self.parent}

    def find(self, x: Tile) -> Tile:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])

        return self.parent[x]

    def union(self, x: Tile, y: Tile) -> bool:
        x, y = self.find(x), self.find(y)

        if x == y:
            return False

        if self.size[x] < self.size[y]:
            x, y = y, x

        self.parent[y] = x
        self.size[x] += self.size[y]

        return True


class State(Enum):
    CONNECTED = auto()
    DISCONNECTED = auto()
    UNDECIDED = auto()


REVERSE_SHAPES = {frozenset(directions): char for char, directions in SHAPES.items()}


def eliminate_subtours(*, edges: Edges, uf: UnionFind, total_tiles: int) -> bool:
    changed = False

    for (a, b), state in edges.items():
        if state != State.UNDECIDED:
            continue

        root = uf.find(a)

        if root == uf.find(b) and uf.size[root] < total_tiles:
            edges[a, b] = State.DISCONNECTED
            changed = True

    return changed


def incident_edges(tile: Tile, edges: Edges) -> list[Edge]:
    i, j = tile
    result = []

    for di, dj in DIRECTIONS.values():
        neighbour = (i + di, j + dj)
        edge = min(tile, neighbour), max(tile, neighbour)

        if edge in edges:
            result.append(edge)

    return result


def propagate_vertex_constraints(*, uf: UnionFind, edges: Edges) -> bool:
    changed = False

    for tile in uf.parent:
        incident = incident_edges(tile, edges)

        connected = [e for e in incident if edges[e] == State.CONNECTED]
        undecided = [e for e in incident if edges[e] == State.UNDECIDED]

        if not undecided:
            continue

        if len(connected) == 2:
            for e in undecided:
                edges[e] = State.DISCONNECTED
                changed = True
        elif len(connected) + len(undecided) == 2:
            for e in undecided:
                edges[e] = State.CONNECTED
                uf.union(*e)
                changed = True
    return changed


def fill2(grid: NDArray):
    uf = UnionFind((i, j) for i, j in np.ndindex(grid.shape) if grid[i, j] != "#")

    edges: Edges = {}

    for tile in uf.parent:
        i, j = tile

        for d in ("S", "E"):
            di, dj = DIRECTIONS[d]
            neighbour = (i + di, j + dj)

            if neighbour not in uf.parent:
                continue

            a, b = grid[tile], grid[neighbour]
            edge = (tile, neighbour)

            if a in SHAPES:
                connected = d in SHAPES[a]
            elif b in SHAPES:
                connected = OPPOSITE[d] in SHAPES[b]
            else:
                edges[edge] = State.UNDECIDED
                continue

            if connected:
                edges[edge] = State.CONNECTED
                uf.union(tile, neighbour)
            else:
                edges[edge] = State.DISCONNECTED

    total_tiles = int(np.count_nonzero(grid != "#"))

    while True:
        changed = propagate_vertex_constraints(uf=uf, edges=edges)
        changed |= eliminate_subtours(edges=edges, uf=uf, total_tiles=total_tiles)

        if not changed:
            break

    assert all(s != State.UNDECIDED for s in edges.values())
    assert uf.size[uf.find(next(iter(uf.parent)))] == total_tiles

    for tile in uf.parent:
        i, j = tile
        directions = set()

        for d, (di, dj) in DIRECTIONS.items():
            neighbour = (i + di, j + dj)
            edge = min(tile, neighbour), max(tile, neighbour)

            if edges.get(edge) == State.CONNECTED:
                directions.add(d)

        assert len(directions) == 2
        grid[tile] = REVERSE_SHAPES[frozenset(directions)]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()
    path = args.input or files("p09").joinpath("input.txt")
    grid = np.array([list(l) for l in path.read_text().strip().split("\n")])
    fill(grid)
    fill2(grid)
    print(score(grid))


if __name__ == "__main__":
    main()
