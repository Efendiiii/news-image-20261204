#!/usr/bin/env python3
"""news-image-20261204 entry point.

Copies the pre-rendered poster (entry.png, sitting next to this file) into
the make.fun output directory. Pure standard library, no network access.

The output directory comes from the MAKEFUN_OUTPUT_DIR environment variable
and defaults to /output. Before copying, the source file is checked to be a
real PNG (magic bytes). After copying, the copy is verified to be the same
size as the source, so a truncated write is caught instead of silently
passing.
"""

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

    print("wrote %s (%d bytes)" % (target, os.path.getsize(target)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
