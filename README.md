# Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026) in Python 3.13.

Each day lives in its own folder (`p01` … `p11`), with `main.py` for part one
and `p2.py` for part two.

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
