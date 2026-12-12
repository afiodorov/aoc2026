import argparse
from importlib.resources import files
from pathlib import Path

from p11.main import Condition, Instruction, Op, parse

type Interval = tuple[int, int]


def reverse_apply(ins: Instruction, result: Interval) -> list[Interval]:
    lo, hi = result

    match ins.op:
        case Op.ADD:
            acc = lo - ins.value, hi - ins.value
        case Op.SUBTRACT:
            acc = ins.value - hi, ins.value - lo

    if ins.condition_value is None:
        return [acc]

    a, b = acc
    c = ins.condition_value

    match ins.condition:
        case Condition.GT:
            executed = max(a, c + 1), b
            skipped = lo, min(hi, c)
        case Condition.LT:
            executed = a, min(b, c - 1)
            skipped = max(lo, c), hi
        case _:
            raise ValueError("Invalid condition")

    return [(x, y) for x, y in (executed, skipped) if x <= y]


def merge(intervals: list[Interval]) -> list[Interval]:
    merged: list[Interval] = []

    for lo, hi in sorted(intervals):
        if merged and lo <= merged[-1][1] + 1:
            a, b = merged[-1]
            merged[-1] = a, max(b, hi)
        else:
            merged.append((lo, hi))

    return merged


def solve(instructions: list[Instruction]) -> int:
    starts: list[Interval] = [(2026, 2026)]

    for instruction in reversed(instructions):
        ends: list[Interval] = []

        for start in starts:
            ends.extend(reverse_apply(instruction, start))

        starts = merge(ends)

    return sum(b - a + 1 for a, b in starts)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()
    path = args.input or files("p11").joinpath("input.txt")
    instructions: list[Instruction] = [
        parse(line) for line in path.read_text().strip().splitlines()
    ]

    print(solve(instructions))


if __name__ == "__main__":
    main()
