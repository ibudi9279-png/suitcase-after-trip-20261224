#!/usr/bin/env python3
"""One line spoken by a suitcase right after the trip.

Candidate selection: I drafted thirteen lines (see build-log.md) around the
suitcase as evidence-carrier rather than complainer: what it brought home
that was never packed, who sat on it to close it, the weight fine, customs
already reacting, and a second actor about to find what is still inside.
Generic overpacking/airport-floor grievances were cut first, since the
judge brief explicitly punishes generic travel complaints. The survivors
were ranked on (1) a grievance only a suitcase could have, (2) how fast
the owner feels accused, (3) deadpan compactness. The chosen line keeps
one physical grievance, one piece of evidence, and a timed reveal in a
five-word close, with no explanatory clause.
"""

import os
import sys

LINE = "You sat on me until I closed over her toothbrush. Your wife lands at six."


def main() -> int:
    # Gate guard: UTF-8 text, 1-160 characters, one line, not blank.
    if not LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("entry violates gate: blank or multi-line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 160:
        print("entry violates gate: length outside 1-160", file=sys.stderr)
        return 1
    LINE.encode("utf-8")  # raises if not encodable

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(LINE.encode("utf-8"))  # no trailing newline
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
