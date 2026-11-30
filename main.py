#!/usr/bin/env python3
"""News Image 29 Nov 2026 — front-page runner.

The entry is one finished picture, entry.png, sitting next to this script.
Running this program drops an exact copy of that picture into the folder the
grader names through MAKEFUN_OUTPUT_DIR, then checks the copy by comparing
SHA-256 digests of the two files.

Only the standard library is used: hashlib, os, shutil, sys and pathlib.
The grading container installs nothing, so nothing else may be imported.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"
EXPECTED_DIGEST = "de109f707f59638a3ebd84485b1ad1dcfdf244b2c69410f7819c1172d231b472"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    """Report a problem on stderr and stop with a failing status."""
    print("front-page runner: " + message, file=sys.stderr)
    raise SystemExit(1)


def sha256_of(path):
    """Return the SHA-256 hex digest of the file at path."""
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        while True:
            chunk = stream.read(1024 * 1024)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def image_next_to_script():
    """Find entry.png in the same directory as this script."""
    folder = Path(__file__).resolve().parent
    picture = folder / IMAGE_NAME
    if not picture.is_file():
        fail("cannot find " + IMAGE_NAME + " beside " + Path(__file__).name)
    return picture


def check_png_signature(path):
    """Make sure the file starts with the eight PNG magic bytes."""
    with open(path, "rb") as stream:
        head = stream.read(8)
    if head != PNG_SIGNATURE:
        fail(IMAGE_NAME + " is not a PNG file")


def output_folder():
    """Return the grader's output folder, creating it if needed."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not target:
        fail("MAKEFUN_OUTPUT_DIR is not set")
    folder = Path(target)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def main():
    """Copy the front page out and prove the copy is exact."""
    source = image_next_to_script()
    check_png_signature(source)
    source_digest = sha256_of(source)
    if source_digest != EXPECTED_DIGEST:
        fail("source digest mismatch: " + source_digest)

    target = output_folder() / IMAGE_NAME
    shutil.copyfile(source, target)

    target_digest = sha256_of(target)
    if target_digest != source_digest:
        fail("copied file digest differs from the source")
    size = target.stat().st_size
    print("front-page runner: copied " + IMAGE_NAME + " (" + str(size) + " bytes)")
    print("front-page runner: sha256 " + target_digest)
    print("front-page runner: copy verified byte-identical at " + str(target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
