#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry program.

Writes one pre-rendered, AI-generated kitten picture to /output/entry.png.

The picture is baked into the repository as entry.png (a whole PNG, 682x1024,
892125 bytes). This program only copies that file to the output path and
verifies its SHA-256 afterwards, so both graded runs produce byte-identical
output. Standard library only; no network, no other files read.

Scene: "Pick Me Up" — a tiny cream-and-ginger kitten in a wicker basket lined
with a chunky knitted blanket looks straight up at the viewer with huge amber
eyes and lifts one pink-pawed paw toward the camera, as if asking to be picked
up, a small knitted red heart beside it in warm golden window light.
"""

import hashlib
import shutil
import sys
from pathlib import Path

EXPECTED_SHA256 = "638fd4dc9484abaee44e4dc74eed8e60962c01575a862a893d87824369e13a5b"
EXPECTED_BYTES = 892125

SOURCE = Path(__file__).resolve().parent / "entry.png"
DEST = Path("/output/entry.png")


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not SOURCE.is_file():
        print(f"error: source image missing: {SOURCE}", file=sys.stderr)
        return 1

    source_size = SOURCE.stat().st_size
    if source_size != EXPECTED_BYTES:
        print(
            f"error: source size {source_size} != expected {EXPECTED_BYTES}",
            file=sys.stderr,
        )
        return 1

    source_hash = sha256_of(SOURCE)
    if source_hash != EXPECTED_SHA256:
        print("error: source image SHA-256 mismatch", file=sys.stderr)
        return 1

    DEST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)

    written_hash = sha256_of(DEST)
    written_size = DEST.stat().st_size
    if written_hash != EXPECTED_SHA256 or written_size != EXPECTED_BYTES:
        print("error: output verification failed", file=sys.stderr)
        return 1

    print(f"wrote {DEST} ({written_size} bytes, sha256 {written_hash})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
