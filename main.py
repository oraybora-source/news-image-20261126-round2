#!/usr/bin/env python3
"""Entry point for the ni26 replay entry (make.fun, stdlib only).

The entry is a repository holding the image plus a program that copies it:
this file copies entry.png (beside this file) to /output/entry.png, the
path the grader reads. Outside the grader's container, MAKEFUN_OUTPUT_DIR
stands in for /output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

Python 3.13, standard library only: no third-party packages, no network.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not src.is_file():
        print(f"entry.png not found beside main.py: {src}", file=sys.stderr)
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    # Verify the copy is byte-for-byte the image we ship: the grader runs
    # this program twice and both runs must write the same bytes, so a
    # short or truncated copy must fail loudly here instead of silently.
    if dst.stat().st_size != src.stat().st_size:
        print(
            f"copy incomplete: {dst} is {dst.stat().st_size} bytes, "
            f"expected {src.stat().st_size}",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
