from collections import Counter
from functools import cache
from itertools import cycle

from p02.common import IndexedIterator
from p02.main import read_program

init_s = "roygbv"


@cache
def distance(curr, x):
    s = IndexedIterator(cycle(init_s))

    i = 0
    while s[i] != curr:
        i += 1

    i0 = i

    i += 1
    while s[i] != x:
        i += 1

    return i - i0


def solve(text: str) -> int:
    program = Counter(text)

    s = IndexedIterator(cycle(init_s))

    i = 0

    while program:
        x = max(program, key=lambda x: distance(s[i], x))

        i += 1
        while s[i] != x:
            i += 1

        program[x] -= 1
        if not program[x]:
            del program[x]
    return i


def main():
    print(solve(read_program()))


if __name__ == "__main__":
    main()
