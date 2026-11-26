#!/usr/bin/env python3
"""Copy the pre-rendered front page to the grader output directory.

Stdlib only: the grader image runs with no third-party packages, so this
program imports nothing beyond os, shutil and sys.
"""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    copied = os.path.getsize(dst)
    if copied != os.path.getsize(src) or copied == 0:
        print("copy failed: size mismatch", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dst, copied))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
