#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Bed Gave — make.fun entry.

Writes exactly one funny line (at most 280 characters) to
/output/entry.txt, as the competition requires: the excuse the bed
gave for not letting you get up, in the bed's own voice. The output
directory can be overridden with MAKEFUN_OUTPUT_DIR for local testing;
the grader's /output is the default.

The line: an apologetic bed, a concrete blanket-tuck detail, then the
twist — a tucked-in sleeper is legally a burrito, and the punchline
lands on the final word, "commute".
"""

import os

LINE = (
    "Sorry — I tucked the warm blanket under both your feet, so legally "
    "you're a burrito now, and burritos don't commute."
)


def main() -> None:
    # Gate checks, mirrored locally so a bad edit fails before submit.
    assert "\n" not in LINE, "entry must be one line"
    assert LINE.strip(), "entry must not be only white space"
    assert 1 <= len(LINE) <= 280, "entry outside 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
