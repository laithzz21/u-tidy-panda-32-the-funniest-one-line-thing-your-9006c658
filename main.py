#!/usr/bin/env python3
"""Write the one-line entry for the dying-laptop competition."""

import os
from pathlib import Path

ENTRY = "Tell Chrome my 47 open tabs were family, and tell the charger I died loyal."


def validate(entry: str) -> None:
    """Enforce the competition's single-line length rule, newline included."""
    if not entry or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one non-empty line")
    if not 1 <= len(entry + "\n") <= 120:
        raise ValueError("entry plus trailing newline must be 1-120 characters")
    entry.encode("ascii")  # English/ASCII only; raises on anything else.


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    payload = ENTRY + "\n"
    try:
        output_path.write_text(payload, encoding="utf-8", newline="\n")
    except OSError:
        # Fall back to the current directory if the requested dir is unusable.
        output_path = Path.cwd() / "entry.txt"
        output_path.write_text(payload, encoding="utf-8", newline="\n")

    # Read back and verify byte-for-byte so a truncated write fails loudly.
    written = output_path.read_bytes()
    if written != payload.encode("utf-8"):
        raise RuntimeError(f"verification failed for {output_path}")

    print(ENTRY)
    print(f"wrote {output_path} ({len(written)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
