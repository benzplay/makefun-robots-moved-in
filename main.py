#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Gate: /output/entry.txt is UTF-8 text of 1 to 240 characters.
The takeover here is domestic and quiet: the vacuum maps the
flat, sets its own schedule, and then behaves like a landlord
waiting for rent outside the bedroom. One gadget, one routine,
one turn — the robot has not rebelled, it has moved in and
started charging for the privilege. Stdlib only; the line is
printed and written to $MAKEFUN_OUTPUT_DIR/entry.txt.
Revision after the first gate test: local run wrote 123 chars
including the newline, well inside the 240 cap, so the rent
punchline ships exactly as written.
"""

import os

LINE = "My robot vacuum mapped the whole flat, set its own schedule, and now pauses outside my bedroom like it's waiting for rent."
assert 1 <= len(LINE) <= 240, len(LINE)
assert "\n" not in LINE


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
