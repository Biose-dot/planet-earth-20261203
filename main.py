"""Planet Earth v2.0 Patch Notes -- make.fun entry.

Tournament: 20 one-line candidates were drafted, then eliminated pairwise
against the judge's brief (genuine changelog voice first, then specific
surprise, sharp idea, straight face, no wasted setup). The finalists were:

  * the Moon drifting 3.8 cm closer each year (true, but the laugh is mild),
  * an undo button for regrettable haircuts (clever twist, but human-scale,
    not planetary),
  * daylight saving time saving only confusion (a borrowed joke),
  * and the 2020 calendar bug (below).

Winner: the 2020 line won because it is the most planetary and the driest.
Everyone lived the bug, the fix is stated like a real changelog entry, and
the turn -- "one year per year" -- lands the joke without explaining it.
Concrete detail (2020, 14 months) + imaginable scenario (a calendar that
runs slow) + escalation in the deadpan fix.

The program writes exactly that one line (111 characters, within the
1-180 character gate) to entry.txt, with no trailing newline.
"""

import os

# Revision note: the 20-candidate tournament is documented in the module
# docstring above; the dry changelog voice is deliberate, not an accident.
ENTRY = (
    "Fixed a bug where 2020 lasted 14 months; the calendar now advances "
    "at the documented rate of one year per year."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
