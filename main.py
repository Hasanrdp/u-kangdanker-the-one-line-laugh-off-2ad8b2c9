#!/usr/bin/env python3
"""One-line laugh-off entry: Do Not Disturb, finally listened to.

Writes exactly one line to /output/entry.txt — no trailing newline —
and verifies the byte count and sha256 against the pinned values
before writing, so a changed line can never slip through silently.
"""

import hashlib
import os

# The pinned entry line — exactly 101 bytes, no trailing newline.
LINE = "I put my phone on Do Not Disturb and it was the first time in years anything actually listened to me."

EXPECTED_BYTES = 101
EXPECTED_SHA256 = "b82116304225cd325fbffe3eccadcad948fe3dac60842c8179528001303cb0bf"


def verify_output(data: bytes) -> None:
    """Check the payload against the pinned byte count and hash."""
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            f"byte count mismatch: got {len(data)}, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"sha256 mismatch: got {digest}")


def report(payload: bytes) -> None:
    """Print a one-line summary of what was written."""
    print(
        f"wrote {len(payload)} bytes to /output/entry.txt "
        f"sha256={hashlib.sha256(payload).hexdigest()}"
    )


def main() -> None:
    payload = LINE.encode("utf-8")
    verify_output(payload)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(payload)
    report(payload)


if __name__ == "__main__":
    main()
