#!/usr/bin/env python3
"""Entrypoint for the Today's News in One Image entry (Monday 7 December 2026).

The front page was pre-rendered in-session with Python + PIL from real,
sourced news of the day and saved as frontpage.png next to this file.
This program only copies that pre-rendered image to /output/entry.png.
It uses the standard library only, reads no network and no files outside
its own directory, and writes the exact same bytes on every run.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "frontpage.png"
DEST = Path("/output") / "entry.png"


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    DEST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    # Guard: refuse to leave behind anything that is not a real PNG.
    with open(DEST, "rb") as fh:
        if fh.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            DEST.unlink()
            raise ValueError("frontpage.png is not a valid PNG")


if __name__ == "__main__":
    main()
