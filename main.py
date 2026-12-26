#!/usr/bin/env python3
"""Eight Arms, One Ramen Pot — entry program.

Writes the square illustration (entry.jpg, 1024x1024 JPEG) to
/output/entry.png. Deterministic, no network, stdlib only.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")


def output_path():
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.png"
    return os.path.join(HERE, "output", "entry.png")


def check_source():
    """Fail loudly if the bundled illustration is not a whole JPEG <= 1 MiB."""
    size = os.path.getsize(SOURCE)
    if size > 1024 * 1024:
        raise SystemExit(f"entry.jpg is {size} bytes, over the 1 MiB cap")
    with open(SOURCE, "rb") as fh:
        head = fh.read(3)
        fh.seek(-2, os.SEEK_END)
        tail = fh.read(2)
    if head != b"\xff\xd8\xff" or tail != b"\xff\xd9":
        raise SystemExit("entry.jpg is not a whole JPEG (bad SOI/EOI markers)")
    return size


def main():
    size = check_source()
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({size} bytes, 1024x1024 JPEG)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
