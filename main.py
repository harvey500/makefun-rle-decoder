import os
import re
import sys
from pathlib import Path

RUN = re.compile(r"([A-Za-z])(\d+)")
CACHE = {}


def expand(text):
    pieces = []
    append = pieces.append
    for letter, digits in RUN.findall(text):
        key = (letter, digits)
        chunk = CACHE.get(key)
        if chunk is None:
            count = int(digits)
            chunk = letter * count
            if count < 100:
                CACHE[key] = chunk
        append(chunk)
    return "".join(pieces)


def decode_file(source, target):
    raw = source.read_text(encoding="utf-8", errors="ignore").strip()
    target.write_text(expand(raw) + "\n", encoding="utf-8")


def main():
    in_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    inputs = sorted(in_dir.glob("*.in")) if in_dir.is_dir() else []
    if inputs:
        out_dir.mkdir(parents=True, exist_ok=True)
        for item in inputs:
            decode_file(item, out_dir / (item.stem + ".out"))
    else:
        sys.stdout.write(expand(sys.stdin.read().strip()) + "\n")


if __name__ == "__main__":
    main()
