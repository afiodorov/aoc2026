"""Run every solution and compare with the known-good answers.

Usage: python check.py [day ...]      e.g. python check.py 3 10
"""

import subprocess
import sys
import time
from pathlib import Path

# (module, extra args) -> expected stdout. No args means the real input.txt.
CASES: list[tuple[str, list[str], str]] = [
    ("p01.main", [], "138371296"),
    ("p01.main", ["p01/sample.txt"], "186276"),
    ("p01.p2", [], "445611491"),
    ("p01.p2", ["p01/sample.txt"], "193050"),
    ("p02.main", [], "3930"),
    ("p02.main", ["p02/sample.txt"], "16"),
    ("p02.main", ["roygbv"], "11"),
    ("p02.p2", [], "6433"),
    ("p02.p2", ["p02/sample2.txt"], "32"),
    ("p03.main", [], "347"),
    ("p03.main", ["p03/sample.txt"], "5"),
    ("p03.main", ["p03/full.txt"], "30"),
    ("p03.p2", [], "1579"),
    ("p03.p2", ["p03/sample2.txt"], "6"),
    ("p04.main", [], "8221"),
    ("p04.main", ["p04/sample.txt"], "16"),
    ("p04.p2", [], "1837"),
    ("p04.p2", ["p04/sample2.txt"], "16"),
    ("p05.main", [], "18798"),
    ("p05.main", ["p05/sample.txt"], "4268"),
    ("p05.p2", [], "41088027"),
    ("p05.p2", ["p05/sample.txt"], "35332647"),
    ("p06.main", [], "854"),
    ("p06.main", ["p06/sample.txt"], "6"),
    ("p06.p2", [], "45,57"),
    ("p07.main", [], "17517,15487"),
    ("p07.main", ["p07/sample.txt"], "10185,13797"),
    ("p07.p2", [], "15699,13150"),
    ("p08.main", [], "gvhjrvqpmrhjqpmg"),
    ("p08.main", ["p08/sample.txt"], "dceacbed"),
    ("p08.p2", [], "qvrmgjqpmgvhjqpr"),
    ("p08.p2", ["p08/sample.txt"], "edebcaac"),
    ("p09.main", [], "7917708420"),
    ("p09.main", ["p09/sample.txt"], "290521"),
    ("p09.main", ["p09/sample2.txt"], "1853455"),
    ("p09.p2", [], "8759181379"),
    ("p09.p2", ["p09/sample.txt"], "662985"),
    ("p09.p2", ["p09/sample2.txt"], "2663193"),
    ("p10.main", [], "53973319680"),
    ("p10.main", ["p10/sample.txt"], "48384"),
    ("p10.p2", [], "1120801500"),
    ("p10.p2", ["p10/sample.txt"], "11424"),
    ("p11.main", [], "1997740"),
    ("p11.main", ["p11/sample.txt"], "3545"),
    ("p11.p2", [], "217035305109676"),
    ("p11.p2", ["p11/sample.txt"], "40"),
]


def main() -> int:
    days = {f"p{int(d):02d}" for d in sys.argv[1:]}
    failed = 0

    for module, args, expected in CASES:
        if days and module.split(".")[0] not in days:
            continue

        if not args and not Path(module.split(".")[0], "input.txt").exists():
            print(f"skip          {module:<28} (no input.txt)")
            continue

        start = time.perf_counter()
        proc = subprocess.run(
            [sys.executable, "-m", module, *args],
            check=False,
            capture_output=True,
            text=True,
        )
        elapsed = time.perf_counter() - start

        got = proc.stdout.strip()
        ok = proc.returncode == 0 and got == expected
        failed += not ok

        label = " ".join([module, *args])
        print(f"{'ok  ' if ok else 'FAIL'} {elapsed:6.2f}s  {label:<28} {got}")
        if not ok:
            print(f"     expected {expected}")
            if proc.stderr:
                print("     " + proc.stderr.strip().splitlines()[-1])

    print(f"\n{failed} failed" if failed else "\nall good")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
