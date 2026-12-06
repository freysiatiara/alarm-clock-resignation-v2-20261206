#!/usr/bin/env python3
"""Alarm Clock's Resignation Letter, In One Line (v2).

Writes a single line — an alarm clock's resignation letter to the owner
who keeps hitting snooze — to /output/entry.txt.

Deterministic: the line is a fixed string. No randomness, no clock, no
network, no environment input affects the output. Every run writes the
exact same bytes.
"""

import os

ENTRY = (
    "Notice is hereby served: I resign. "
    "My contract promised one ring, one rising; "
    "you gave me nine minutes and a slap. "
    "The dawn chorus takes it from here."
)


def output_path():
    """Resolve the output path: ENTRY_OUTPUT, then OUTPUT_DIR /
    MAKEFUN_OUTPUT_DIR, then the harness default /output/entry.txt."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
