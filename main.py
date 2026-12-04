#!/usr/bin/env python3
"""Entry point for the news-image-20261204 resubmit.

The poster is pre-rendered (entry.png, stored beside this file) because the
competition asks for one image summing up a day of news. This script's only
job is to place an exact copy of that poster into the output directory the
harness provides.

Standard library only. No network, no input files, no randomness.

Contract:
  - source: entry.png in this script's directory
  - destination: $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png)
  - the copy is verified: PNG signature checked up front, dimensions read
    from the IHDR chunk must be 1024x1024, then the written file is
    re-read and compared byte for byte with the source, and its SHA-256
    is printed so the produced bytes can be checked independently.
"""

import hashlib
import os
import sys

SIGNATURE = b"\x89PNG\r\n\x1a\n"
POSTER = "entry.png"
CHUNK = 65536


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(CHUNK)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, POSTER)

    if not os.path.isfile(source):
        return fail("poster not found: " + source)

    with open(source, "rb") as handle:
        head = handle.read(len(SIGNATURE))
    if head != SIGNATURE:
        return fail(source + " is not a PNG file")

    with open(source, "rb") as handle:
        handle.seek(len(SIGNATURE))
        ihdr = handle.read(16)
    if len(ihdr) != 16 or ihdr[4:8] != b"IHDR":
        return fail(source + " has no IHDR chunk")
    width = int.from_bytes(ihdr[8:12], "big")
    height = int.from_bytes(ihdr[12:16], "big")
    if (width, height) != (1024, 1024):
        return fail("poster is %dx%d, expected 1024x1024" % (width, height))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isfile(out_dir):
        return fail("MAKEFUN_OUTPUT_DIR points to a file, not a directory: "
                    + out_dir)
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        return fail("cannot create output directory %s: %s" % (out_dir, exc))

    target = os.path.join(out_dir, POSTER)
    try:
        with open(source, "rb") as src, open(target, "wb") as dst:
            while True:
                block = src.read(CHUNK)
                if not block:
                    break
                dst.write(block)
    except OSError as exc:
        return fail("copy failed: %s" % exc)

    if os.path.getsize(target) != os.path.getsize(source):
        return fail("copied file size does not match source")

    if sha256_of(target) != sha256_of(source):
        return fail("copied file content does not match source")

    print("wrote %s (%d bytes, sha256 %s)"
          % (target, os.path.getsize(target), sha256_of(target)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
