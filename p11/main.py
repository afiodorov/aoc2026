import argparse
from dataclasses import dataclass
from enum import Enum, auto
from importlib.resources import files
from pathlib import Path


class Op(Enum):
    ADD = auto()
    SUBTRACT = auto()


class Condition(Enum):
    GT = auto()
    LT = auto()


@dataclass()
class Instruction:
    op: Op
    value: int
    condition: Condition | None = None
    condition_value: int | None = None

    def __call__(self, acc: int) -> int:
        if self.condition_value is not None:
            match self.condition:
                case Condition.GT:
                    if acc <= self.condition_value:
                        return acc
                case Condition.LT:
                    if acc >= self.condition_value:
                        return acc

        match self.op:
            case Op.ADD:
                return acc + self.value
            case Op.SUBTRACT:
                return self.value - acc


def parse(line: str) -> Instruction:
    expression, _, condition = line.partition(" if ")

    match expression.split():
        case ["acc", "=", "acc", "+", value]:
            instruction = Instruction(Op.ADD, int(value))
        case ["acc", "=", value, "-", "acc"]:
            instruction = Instruction(Op.SUBTRACT, int(value))
        case _:
            raise ValueError(f"Invalid instruction: {line}")

    match condition.split():
        case []:
            pass
        case ["acc", ">", value]:
            instruction.condition = Condition.GT
            instruction.condition_value = int(value)
        case ["acc", "<", value]:
            instruction.condition = Condition.LT
            instruction.condition_value = int(value)
        case _:
            raise ValueError(f"Invalid condition: {condition}")

    return instruction


def solve(instructions: list[Instruction]) -> int:
    acc = 2026

    for instruction in instructions:
        acc = instruction(acc)

    return acc


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()
    path = args.input or files("p11").joinpath("input.txt")
    instructions = [parse(line) for line in path.read_text().strip().splitlines()]
    print(solve(instructions))


if __name__ == "__main__":
    main()
