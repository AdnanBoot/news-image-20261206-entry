#!/usr/bin/env python3
"""Entrypoint for news-image-20261206: verify entry.png SHA-256 and copy to output."""

from __future__ import annotations

import hashlib
import os
from pathlib import Path
import shutil
import sys

EXPECTED_SHA256 = "9f856570eb4f5621fcb5fa1602496d6b8f2c5d08e4e136f0b6006266b5d3203e"


def file_sha256(path: Path) -> str:
    """Return the lowercase hex SHA-256 digest for the given file."""
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        while chunk := handle.read(65536):
            hasher.update(chunk)
    return hasher.hexdigest()


def main() -> int:
    """Verify entry.png against EXPECTED_SHA256 and copy it to MAKEFUN_OUTPUT_DIR."""
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        print(f"error: missing {src}", file=sys.stderr)
        return 1

    actual = file_sha256(src)
    if actual != EXPECTED_SHA256:
        print(
            f"error: sha256 mismatch for {src}: expected {EXPECTED_SHA256}, got {actual}",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    dst = output_dir / "entry.png"
    shutil.copy2(src, dst)
    print(f"verified {src} ({actual}) -> {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
