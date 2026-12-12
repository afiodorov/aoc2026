# Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026) in Python 3.13.

Each day lives in its own folder (`p01` … `p11`), with `main.py` for part one
and `p2.py` for part two.

## Solutions

| Day | Part one | Part two |
| --- | --- | --- |
| [1: Dusty Shed](https://adventofcode.com/2026/day/1) | `Counter`, product of the three most common IDs | Same, three least common |
| [2: Fulminating Farmland](https://adventofcode.com/2026/day/2) | Walk the cyclic `roygbv` pattern, summing the distance to each next colour | Greedy: always spend the remaining colour that is furthest ahead |
| [3: Foggy Forest](https://adventofcode.com/2026/day/3) | Brute force over every side length and top-left corner | Rotated squares described by an offset pair `(a, b)` inside an `a + b` bounding box; brute force over offsets and positions |
| [4: Perilous Pier](https://adventofcode.com/2026/day/4) | Try each period in increasing order; it fits if every residue class holds at most one known colour | Same check on the lines joined into one barcode |
| [5: Rhythmic Factory](https://adventofcode.com/2026/day/5) | Enumerate every button sequence of length ≤ 3 | Depth-first flood fill over reachable values, capped at four digits |
| [6: Obscured Airfield](https://adventofcode.com/2026/day/6) | BFS from the four corners (the degree-2 lights); the centre is the light equidistant from all of them | BFS from the three anchored lights identifies which corner is which by distance signature; the target's coordinates follow from its distances to two corners |
| [7: Lava Flows](https://adventofcode.com/2026/day/7) | Memoised recursive resolution of the definitions | Every statement becomes a linear equation; solve the whole system by least squares (`numpy.linalg.lstsq`) |
| [8: Word Pass](https://adventofcode.com/2026/day/8) | Simulate the string extension | Never build the string: map an index back to the position it was copied from (the step comes from a triangular-number formula) until it lands in the seed |
| [9: Peaceful Parlor](https://adventofcode.com/2026/day/9) | Constraint propagation to a fixed point: fill a tile when its neighbours leave one possible shape | Edge-based propagation (every tile has exactly two connections) plus union-find subtour elimination: forbid any edge that would close a loop too early |
| [10: Icy Expanse](https://adventofcode.com/2026/day/10) | BFS from each robot to its nearest shelter | A* over the joint positions of all robots; heuristic is the largest single-robot BFS distance to a shelter |
| [11: Sprawling Warehouse](https://adventofcode.com/2026/day/11) | Interpret the program | Run it backwards on sets of intervals: start from `{2026}`, take the preimage through each instruction (executed and skipped branches), merge, count |

## Running

Puzzle inputs are not in the repo. Save yours as `pNN/input.txt`, then:

```bash
python -m p03.main                  # part one, on p03/input.txt
python -m p03.p2                    # part two
python -m p03.main p03/sample.txt   # on any other file
```

Days 7, 9 and 10 need `numpy`.

## Checking

```bash
make check             # run every part and compare with the known answers
python check.py 3 10   # only some days
```

The expected answers for the real inputs in `check.py` are for my inputs;
yours will differ. Days without an `input.txt` are skipped, so the sample
checks still run on a fresh clone.

`make format` sorts imports and formats with `ruff`.
