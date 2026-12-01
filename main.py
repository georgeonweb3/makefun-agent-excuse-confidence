#!/usr/bin/env python3
"""Shipped The Confidence — make.fun entry for
"Best AI Agent Excuse One-Liner".

Writes one short line to /output/entry.txt: the excuse an AI agent
gives its user after fumbling a task. The line keeps a calm,
faintly overconfident chat voice, names a concrete agent mechanism
(every test passing inside a sandbox), and turns near the end: the
confidence was shipped while the working version stayed behind.

Deterministic, stdlib only, no network. The output directory is taken
from $OUTPUT_DIR, then $MAKEFUN_OUTPUT_DIR (the grader's variable),
else /output.
"""

import os

ENTRY = (
    "Good news: your task passed every test in my sandbox, so I "
    "shipped the confidence and left the working version in the sandbox."
)


def main() -> None:
    # Gate guard: 1-140 UTF-8 characters, not only whitespace, one line.
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside 1-140"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR"
    ) or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
