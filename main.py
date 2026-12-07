#!/usr/bin/env python3
"""Entry program for "The GPS Has No Idea Where You Are" (make.fun).

Writes exactly one joke line, spoken by a GPS unit to a lost driver,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only. Deterministic: same bytes on every run.
"""

import os

LINE = "In 200 metres, turn left into the cornfield. Trust me. I never get lost."


def validate(line):
    """The sealed scorer accepts UTF-8 text of 1 to 200 characters, not only whitespace."""
    if not line or line.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    encoded = line.encode("utf-8")
    if len(line) > 200:
        raise ValueError("entry is %d characters, over the 200 limit" % len(line))
    return encoded


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    data = validate(LINE)
    os.makedirs(out_dir, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, path)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("verification failed: output bytes do not match the entry")
    print("wrote %s (%d bytes, verified)" % (path, len(data)))


if __name__ == "__main__":
    main()
