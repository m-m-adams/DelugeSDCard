#!/usr/bin/env python3
"""Check the card contents: every sample a preset or song uses exists, and everything is credited.

    python3 tools/check_card.py [--samples DIR]

--samples points at the folder that holds SAMPLES/ if it isn't the card folder.
Exits with 1 if anything is wrong.
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARD = ROOT / "card"
CARD_FOLDERS = ["KITS", "SYNTHS", "SONGS", "SAMPLES", "MIDI_DEVICES"]
FILE_NAME = re.compile(r'<file(?:Name|Path)>([^<]+)</|file(?:Name|Path)="([^"]+)"')
ENTITIES = {"&amp;": "&", "&apos;": "'", "&quot;": '"', "&lt;": "<", "&gt;": ">"}
LFS_POINTER = b"version https://git-lfs"


def unescape(text):
    return re.sub(r"&\w+;", lambda m: ENTITIES.get(m[0], m[0]), text)


def files_under(folder):
    """All files below folder, leaving out .git and other hidden files."""
    if not folder.is_dir():
        return []
    found = (p for p in folder.rglob("*") if p.is_file())
    return sorted(p for p in found if not any(part.startswith(".") for part in p.relative_to(folder).parts))


def check(samples_root):
    problems = []
    files = []
    for name in CARD_FOLDERS:
        root = samples_root if name == "SAMPLES" else CARD
        found = files_under(root / name)
        if not found:
            problems.append(f"{name} is empty or missing")
        files += [(p.relative_to(root).as_posix(), p) for p in found]

    # The Deluge's card format ignores case, so compare paths that way
    by_path = {}
    spellings = {}
    for rel, path in files:
        by_path[rel.lower()] = path
        parts = rel.split("/")
        for i in range(1, len(parts) + 1):
            prefix = "/".join(parts[:i])
            other = spellings.setdefault(prefix.lower(), prefix)
            if other != prefix:
                problems.append(f"names differ only by case: {other} and {prefix}")
        if re.search(r'[<>:"\\|?*\x00-\x1f]', rel) or any(p.endswith((" ", ".")) for p in parts):
            problems.append(f"name not allowed on the card: {rel}")
        if path.suffix.lower() == ".wav":
            with path.open("rb") as f:
                head = f.read(len(LFS_POINTER))
            if head == LFS_POINTER:
                problems.append(f"sample not downloaded, run 'git lfs pull': {rel}")
            elif head[:4] != b"RIFF":
                problems.append(f"not a WAV file: {rel}")

    presets = [(r, p) for r, p in files if r.startswith(("KITS/", "SYNTHS/", "SONGS/")) and p.suffix.lower() == ".xml"]
    used = set()
    for rel, path in presets:
        for match in FILE_NAME.finditer(path.read_text(encoding="utf-8", errors="replace")):
            sample = unescape(match[1] or match[2])
            used.add(sample.lower())
            if sample.lower() not in by_path:
                problems.append(f"{rel} needs a missing sample: {sample}")

    credits = (CARD / "CREDITS.md").read_text(encoding="utf-8")
    names = {cell.strip() for line in credits.splitlines() if line.startswith("|") for cell in line.split("|")}
    needed = {rel.split("/")[2] for rel, _ in files if rel.startswith("SAMPLES/Artists/")}
    needed |= {path.stem for rel, path in presets if "/COMMUNITY/" in rel}
    needed |= {path.stem for rel, path in presets if rel.startswith(("KITS/Factory/", "SONGS/"))}
    problems += [f"not in CREDITS.md: {name}" for name in sorted(needed - names)]

    wavs = sum(p.suffix.lower() == ".wav" for _, p in files)
    print(f"{len(presets)} presets and songs, {wavs} samples ({len(used)} used), {len(files)} files")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--samples", type=Path, default=CARD, help="folder that holds SAMPLES/")
    problems = check(parser.parse_args().samples.resolve())
    for problem in problems:
        print("PROBLEM:", problem)
    print(f"{len(problems)} problems" if problems else "Card is good")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
