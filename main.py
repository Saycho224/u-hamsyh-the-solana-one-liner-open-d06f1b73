#!/usr/bin/env python3
"""Copy entry.txt to the make.fun output directory and verify the copy.

Standard library only. Reads entry.txt from the directory this script
lives in and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output). The copy is verified by size and SHA-256, and the script
exits non-zero on any mismatch.
"""

import hashlib
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.txt"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.txt"

    data = SRC.read_bytes()
    dst.write_bytes(data)

    got = dst.read_bytes()
    if len(got) != len(data):
        print(
            f"ERROR: size mismatch after copy: "
            f"expected {len(data)} bytes, got {len(got)} bytes",
            file=sys.stderr,
        )
        return 1

    expected_hash = hashlib.sha256(data).hexdigest()
    got_hash = hashlib.sha256(got).hexdigest()
    if got_hash != expected_hash:
        print(
            f"ERROR: sha256 mismatch after copy: "
            f"expected {expected_hash}, got {got_hash}",
            file=sys.stderr,
        )
        return 1

    print(f"Wrote {dst} ({len(data)} bytes, sha256 {expected_hash})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
