"""Validate newest-first CalVer headings without changing the changelog."""

import re
import sys
from datetime import date
from pathlib import Path


def check(path):
    previous = None
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        if fence:
            if re.fullmatch(fence + r"+\s*", line.strip()):
                fence = None
            continue
        opening = re.match(r" {0,3}(`{3,}|~{3,})", line)
        if opening:
            fence = opening.group(1)
            continue
        if not line.startswith("## "):
            continue
        match = re.fullmatch(r"## \[([0-9]{4})\.([0-9]{2})\.([0-9]{2})\.([1-9][0-9]*)\]", line.rstrip())
        if not match:
            raise ValueError(f"Line {number}: expected ## [YYYY.MM.DD.N]")
        year, month, day, counter = map(int, match.groups())
        current = date(year, month, day), counter
        if previous:
            if current >= previous:
                raise ValueError(f"Line {number}: duplicate or out-of-order revision")
            expected = counter + 1 if previous[0] == current[0] else 1
            if previous[1] != expected:
                raise ValueError(f"Revision gap on {previous[0]}")
        previous = current
    if not previous:
        raise ValueError("No revisions found")
    if previous[1] != 1:
        raise ValueError(f"Revision gap on {previous[0]}")


if __name__ == "__main__":
    try:
        check(Path(sys.argv[1]))
    except ValueError as error:
        sys.exit(str(error))
