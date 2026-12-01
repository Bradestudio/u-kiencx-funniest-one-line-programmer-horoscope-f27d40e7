#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope (make.fun, program/v1).

Standard library only. Writes one horoscope line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). No network, no file reads, no
randomness, no local imports: every run writes identical bytes.

The line (148 characters, gate allows 1-159):
  Venus aligns with your sprint board: the feature you estimated at
  two points will take two weeks, and everyone will pretend this is
  new information.

Why this line: it opens as a straight horoscope ("Venus aligns with
your sprint board"), stays second-person forecast throughout, and
lands the sting only in the last clause -- the universal, quietly
embarrassing truth that a two-point estimate becomes two weeks of
work while the whole team acts like nobody saw it coming. No stock
material: no 404, no coffee, no "works on my machine", no reboot joke.
"""

import os
from pathlib import Path

LINE = (
    "Venus aligns with your sprint board: the feature you estimated "
    "at two points will take two weeks, and everyone will pretend "
    "this is new information."
)

# Gate: 1 to 159 characters, not only whitespace.
assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} chars"
assert LINE.strip(), "line is blank"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")  # no trailing newline
    print(f"wrote {out_path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
