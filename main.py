#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one fixed, deterministic status line to /output/entry.txt
(or ./output/entry.txt when /output is not writable, e.g. local runs).

Python 3 standard library only. No network, no randomness, no clock.
"""

import os

# One line, three beats of a standup (shipped / working on / blocked),
# joined with single spaces so the entry stays exactly one line.
SHIPPED = "Shipped: 3 PRs, 0 regressions, 47 Slack reactions."
WORKING_ON = "Working on: the flaky test that only fails when I watch it."
BLOCKED = "Blocked: my own confidence, at 62% and dropping."

ENTRY = " ".join((SHIPPED, WORKING_ON, BLOCKED))


def main() -> None:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        out_dir = "/output"
    else:
        out_dir = os.environ.get("OUTPUT_DIR") or os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
