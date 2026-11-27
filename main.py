# news-image-20261127 entry: copy the front-page image to the output dir.
#
# The entry is a single 1024x1024 PNG ("THE WORLD TODAY", Friday 27 November
# 2026) that this program ships beside it as entry.png. The program does no
# drawing at run time: it checks the shipped file is a whole PNG inside the
# 1 MiB cap, copies it to the output directory, and verifies the copy byte
# for byte. No network, no randomness, no environment input — both runs of
# the grader write identical bytes.
#
# Run it the way the grader does, with MAKEFUN_OUTPUT_DIR standing in for
# /output outside the sandbox:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import hashlib
import os
import shutil
import sys

# The PNG signature: the first eight bytes of every PNG file.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
# The gate's size cap for the entry image.
MAX_BYTES = 1_048_576


def fail(message):
    print(f"main.py: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(source):
        fail(f"missing shipped image: {source}")

    with open(source, "rb") as handle:
        data = handle.read()

    if len(data) > MAX_BYTES:
        fail(f"entry.png is {len(data)} bytes, over the {MAX_BYTES} cap")
    if data[:8] != PNG_MAGIC:
        fail("entry.png does not start with the PNG signature")
    # A whole PNG ends with the IEND chunk: 4-byte length 0, "IEND", CRC.
    if data[-12:] != b"\x00\x00\x00\x00IEND\xaeB`\x82":
        fail("entry.png does not end with the PNG IEND chunk")

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, target)

    with open(target, "rb") as handle:
        written = handle.read()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        fail("written copy does not match the shipped image")
    print(f"main.py: wrote {target} ({len(written)} bytes)")


if __name__ == "__main__":
    main()
