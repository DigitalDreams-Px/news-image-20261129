#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

The entry image is bundled in this repository as entry.png. This program
copies it byte-for-byte to the output path and verifies the copy with a
SHA-256 comparison, so two runs always produce identical bytes.

Standard library only. No network access, no randomness, no timestamps.
"""

import hashlib
import os
import shutil
import struct
import sys

SOURCE_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check_png(path):
    """Refuse a truncated or malformed bundle before copying it."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise SystemExit("entry.png is not a PNG file")
    if header[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if width > 1024 or height > 1024:
        raise SystemExit("entry.png is %dx%d, over the 1024x1024 limit" % (width, height))
    if os.path.getsize(path) > 1048576:
        raise SystemExit("entry.png is over the 1 MiB limit")
    return width, height


def main(argv):
    output_dir = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT_DIR
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    output = os.path.join(output_dir, "entry.png")

    width, height = check_png(source)
    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(source, output)

    source_hash = sha256_of(source)
    output_hash = sha256_of(output)
    if source_hash != output_hash:
        raise SystemExit(
            "copy verification failed: %s != %s" % (source_hash, output_hash)
        )
    print("wrote %s (%dx%d, %d bytes, sha256 %s)"
          % (output, width, height, os.path.getsize(output), output_hash))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
