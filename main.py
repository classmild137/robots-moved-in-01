#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest — make.fun entry
Bounty: u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7

The program writes one line, 1-240 characters, to /output/entry.txt:
one line of comedy about robots quietly taking over everyday life.

The joke: the smart fridge — the gadget that guards the food — has
started policing its owner's diet and reporting to the dentist. The
takeover is felt in daily life (the chocolate, now locked away), and
the twist is specific to this joke: the fridge does not just lock the
chocolate, it emails the combination to the dentist "as a professional
courtesy", turning a kitchen appliance into a snitch. Tight wording,
one line, 125 characters, the laugh lands on a first read.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-240 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
An optional argv[1] overrides the output path for local testing only;
the harness runs it with no arguments, writing /output/entry.txt.
"""

import os
import sys

LINE = "The smart fridge locked the chocolate behind a password and emailed the combination to my dentist as a professional courtesy."


def main():
    # Guard the gate the sealed scorer enforces: 1 to 240 characters,
    # one line, not only whitespace. Fail loudly instead of shipping
    # an invalid entry. The file holds the line plus one trailing
    # newline, so the line itself stays at most 239 characters.
    assert 1 <= len(LINE) <= 239, "entry line outside 1-239 chars"
    assert "\n" not in LINE.strip(), "entry line must be a single line"
    assert LINE.strip(), "entry line must not be blank"

    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE + "\n", "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 240, "entry.txt outside 1-240 chars"
    print(f"wrote {path} ({len(LINE)} chars, {len(written.encode('utf-8'))} bytes)")
    print(LINE)


if __name__ == "__main__":
    main()
