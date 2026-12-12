import argparse
from collections import defaultdict, deque
from importlib.resources import files
from importlib.resources.abc import Traversable
from pathlib import Path
from typing import Any


def distances(graph: defaultdict[int, set[int]], start: int) -> dict[int, int]:
    result: dict[int, int] = {start: 0}
    queue = deque()
    queue.append((start, 0))
    while queue:
        node, distance = queue.popleft()
        for neighboor in graph[node]:
            if not neighboor in result:
                result[neighboor] = distance + 1
                queue.append((neighboor, distance + 1))
    return result


def parse_graph(path: Traversable | Any) -> defaultdict[int, set[int]]:
    graph: defaultdict[int, set[int]] = defaultdict(set)
    for line in path.read_text().strip().split():
        x, *y = line.split("-")
        for z in y[0].split(","):
            graph[int(x)].add(int(z))
            graph[int(z)].add(int(x))

    return graph


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()

    path = args.input or files("p06").joinpath("input.txt")
    graph = parse_graph(path)

    r: defaultdict[int, dict[int, int]] = defaultdict(dict)
    corners = {node for node, neighbours in graph.items() if len(neighbours) == 2}

    for corner in corners:
        for node, d in distances(graph, corner).items():
            r[node][corner] = d

    print(min(r.items(), key=lambda x: len(set(x[1].values())))[0])


if __name__ == "__main__":
    main()
