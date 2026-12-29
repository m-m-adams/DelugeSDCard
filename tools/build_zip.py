#!/usr/bin/env python3
"""Build the zip that people copy onto an SD card. Runs the card check first.

    python3 tools/build_zip.py [--samples DIR] [output.zip]
"""
import argparse
import sys
import zipfile
from pathlib import Path

from check_card import CARD_FOLDERS, ROOT, check, files_under

# Folders the Deluge expects that start out empty
EMPTY_FOLDERS = ["SONGS", "SAMPLES/RECORD", "SAMPLES/RESAMPLE"]
RELEASE_LIMIT = 2 * 1024**3  # GitHub refuses release files of 2 GiB or more


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--samples", type=Path, default=ROOT, help="folder that holds SAMPLES/")
    parser.add_argument("output", nargs="?", type=Path, default=ROOT / "build" / "DelugeSDCard.zip")
    args = parser.parse_args()
    samples = args.samples.resolve()

    problems = check(samples)
    if problems:
        print("\n".join(problems))
        return 1

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.output, "w", zipfile.ZIP_DEFLATED, compresslevel=1) as z:
        for name in EMPTY_FOLDERS:
            z.mkdir(name)
        z.write(ROOT / "CREDITS.md", "CREDITS.md")
        for name in CARD_FOLDERS:
            root = samples if name == "SAMPLES" else ROOT
            for path in files_under(root / name):
                z.write(path, path.relative_to(root).as_posix())
    size = args.output.stat().st_size
    print(f"{args.output}: {size / 1024**2:.0f} MB")
    if size >= RELEASE_LIMIT:
        print("Too big for a GitHub release")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
