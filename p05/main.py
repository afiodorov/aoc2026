import argparse
from dataclasses import dataclass
from enum import Enum, auto
from functools import reduce
from importlib.resources import files
from itertools import product
from pathlib import Path


class Op(Enum):
    APPEND = auto()
    MUL = auto()
    DIV = auto()
    REPLACE = auto()
    OCT = auto()
    BKSP = auto()


@dataclass(frozen=True)
class Button:
    op: Op
    a: int = 0
    b: int = 0

    @classmethod
    def parse(cls, s: str) -> "Button":
        s = s.strip().removeprefix("[").removesuffix("]")

        match s:
            case "oct":
                return cls(Op.OCT)
            case "bksp":
                return cls(Op.BKSP)
            case _ if "->" in s:
                a, b = map(int, s.split("->"))
                return cls(Op.REPLACE, a, b)
            case _ if s.startswith("*"):
                return cls(Op.MUL, int(s[1:]))
            case _ if s.startswith("/"):
                return cls(Op.DIV, int(s[1:]))
            case _:
                return cls(Op.APPEND, int(s))

    def __call__(self, x: int) -> int:
        match self.op:
            case Op.APPEND:
                return int(f"{x}{self.a}")
            case Op.MUL:
                return x * self.a
            case Op.DIV:
                return x // self.a
            case Op.REPLACE:
                return int(str(x).replace(str(self.a), str(self.b)))
            case Op.OCT:
                return int(format(x, "o"))
            case Op.BKSP:
                return x // 10


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()

    path = args.input or files("p05").joinpath("input.txt")
    instructions = [Button.parse(x) for x in path.read_text().strip().split()]
    result = [p for k in range(3 + 1) for p in product(instructions, repeat=k)]
    distinct = set()
    for r in result:
        distinct.add(reduce(lambda x, b: b(x), r, 0))
    print(sum(distinct))


if __name__ == "__main__":
    main()
