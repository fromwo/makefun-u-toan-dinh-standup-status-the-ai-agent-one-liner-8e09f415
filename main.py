#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one fixed, deterministic status line to /output/entry.txt
(or ./output/entry.txt when /output is not writable, e.g. local runs).

Python 3 standard library only. No network, no randomness, no clock.
"""

import os

ENTRY = (
    "Shipped: 3 PRs, 0 regressions. Working on: the flaky test that "
    "only fails when I watch it. Blocked: my own confidence, "
    "currently at 62% and falling."
)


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
