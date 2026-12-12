import argparse
from collections import defaultdict
from dataclasses import dataclass
from enum import Enum, auto
from importlib.resources import files
from pathlib import Path


class Kind(Enum):
    AT = auto()
    BETWEEN = auto()
    OFFSET = auto()


@dataclass(frozen=True)
class Location:
    name: str
    kind: Kind
    at: tuple[int, int] | None = None
    between: frozenset[str] | None = None
    offset: tuple[int, int] | None = None
    relative_to: str | None = None

    @classmethod
    def parse(cls, line: str) -> "Location":
        match line.split():
            case [name, "is", "at", coords]:
                x, y = map(int, coords.split(","))
                return cls(name, Kind.AT, at=(x, y))

            case [name, "is", "between", a, "and", b]:
                return cls(name, Kind.BETWEEN, between=frozenset({a, b}))

            case [name, "is", coords, "from", ref]:
                dx, dy = map(int, coords.split(","))
                return cls(
                    name,
                    Kind.OFFSET,
                    offset=(dx, dy),
                    relative_to=ref,
                )

            case _:
                raise ValueError(f"Invalid location: {line}")


def resolve(
    locations, start, resolved: dict[str, tuple[int, int]] | None = None
) -> tuple[int, int]:
    if resolved is None:
        resolved = {}

    if start in resolved:
        return resolved[start]

    for loc in locations[start]:
        try:
            match loc.kind:
                case Kind.AT:
                    result = loc.at

                case Kind.BETWEEN:
                    x, y = loc.between
                    a = resolve(locations, x, resolved)
                    b = resolve(locations, y, resolved)
                    result = (a[0] + b[0]) // 2, (a[1] + b[1]) // 2

                case Kind.OFFSET:
                    a = resolve(locations, loc.relative_to, resolved)
                    result = a[0] + loc.offset[0], a[1] + loc.offset[1]

                case _:
                    raise ValueError

        except ValueError:
            continue

        resolved[start] = result
        return result

    raise ValueError(f"Cannot resolve {start}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()

    path = args.input or files("p07").joinpath("input.txt")
    locations = defaultdict(list)

    for line in path.read_text().strip().splitlines():
        loc = Location.parse(line)
        locations[loc.name].append(loc)

    print(",".join(str(x) for x in resolve(locations, "SHOVEL")))


if __name__ == "__main__":
    main()
