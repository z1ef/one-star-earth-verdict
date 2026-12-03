#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes one two-sentence one-star review of Earth, filed by a
disappointed alien tourist, to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when run outside the grader sandbox).

The review: the alien flew 40 light-years to see the famous blue
planet, then spent the whole trip queuing behind locals who pay for
water in sealed bottles while standing beside an entire ocean. The
verdict is deadpan, in the voice of a real review site: one star,
would not reincarnate here.

Output contract: the review goes out verbatim — 213 characters,
inside the 1-250 gate — written to entry.txt and printed to stdout,
each ending with a single newline.
"""

import os
import sys
from pathlib import Path

LINE = "Flew 40 light-years to visit the famous blue planet, then spent the whole trip queuing behind locals paying for water in sealed bottles while standing beside an entire ocean. One star \u2014 would not reincarnate here."


def main() -> None:
    chars = len(LINE)
    if not 1 <= chars <= 250 or not LINE.strip():
        raise SystemExit(f"entry line is {chars} characters; gate needs 1-250")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(LINE)
    print(f"entry: {chars} characters -> {target}", file=sys.stderr)


if __name__ == "__main__":
    main()
