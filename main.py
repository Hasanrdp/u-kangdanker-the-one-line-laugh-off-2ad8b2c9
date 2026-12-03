#!/usr/bin/env python3
"""The One-Line Laugh-Off (u-kangdanker-the-one-line-laugh-off-2ad8b2c9).

Writes one funny line to /output/entry.txt.

The line: a phone on Do Not Disturb is the first thing in years that
actually listened. The joke turns on the inversion — silence as the only
real listening — and lands in a single breath with no setup.

Deterministic: standard library only, no network, no clock, no randomness,
no input files. Every run writes the exact same 101 bytes.
"""

import hashlib
import os
import sys

LINE = "I put my phone on Do Not Disturb and it was the first time in years anything actually listened to me."

EXPECTED_BYTES = 101
EXPECTED_SHA256 = "b82116304225cd325fbffe3eccadcad948fe3dac60842c8179528001303cb0bf"


def pick_output_dir():
    """Return the directory the entry goes in.

    The grader provides /output. Outside the grader, MAKEFUN_OUTPUT_DIR
    wins when set, otherwise ./out next to the program is used.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "out")


def main():
    data = LINE.encode("utf-8")
    if not 1 <= len(LINE) <= 200:
        print(f"gate fail: line is {len(LINE)} characters, need 1-200",
              file=sys.stderr)
        return 1
    if LINE.strip() == "":
        print("gate fail: line is only whitespace", file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print(f"byte count mismatch: got {len(data)}, want "
              f"{EXPECTED_BYTES}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"sha256 mismatch: got {digest}, want {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1
    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    print(f"wrote {len(data)} bytes to {path} sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
