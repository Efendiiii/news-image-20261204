#!/usr/bin/env python3
"""news-image-20261204 entry point.

Copies the pre-rendered poster (entry.png, sitting next to this file) into
the make.fun output directory. Pure standard library, no network access.

The output directory comes from the MAKEFUN_OUTPUT_DIR environment variable
and defaults to /output. Before copying, the source file is checked to be a
real PNG (magic bytes). After copying, the destination file is read back and
compared byte-for-byte against the source, and the SHA-256 hex digest of the
written file is printed — so a corrupted or truncated write is caught
instead of silently passing, and the exact bytes produced can be checked
against the known digest of the source poster.
"""

import hashlib
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
SOURCE_NAME = "entry.png"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)

    with open(source, "rb") as handle:
        magic = handle.read(len(PNG_MAGIC))
    if magic != PNG_MAGIC:
        print("error: %s is not a PNG file" % source, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, SOURCE_NAME)

    shutil.copyfile(source, target)

    if os.path.getsize(target) != os.path.getsize(source):
        print("error: copied file size does not match source", file=sys.stderr)
        return 1

    with open(source, "rb") as handle:
        source_bytes = handle.read()
    with open(target, "rb") as handle:
        target_bytes = handle.read()
    if target_bytes != source_bytes:
        print("error: copied file content does not match source", file=sys.stderr)
        return 1

    digest = hashlib.sha256(target_bytes).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (target, len(target_bytes), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
