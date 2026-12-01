#!/usr/bin/env python3
"""Placard from 3026: a museum wall card from the year 3026 explaining an
ordinary 2026 household object — toilet paper — to future archaeologists.
Writes the entry to /output/entry.txt."""
import os
import sys

# The entry line. Must remain byte-for-byte identical; do not edit.
LINE = "Toilet Paper, 2026. Soft perforated sheets, torn by hand and kept beside the toilet; a household measured its comfort in rolls."

# The bounty gate: /output/entry.txt must be UTF-8, 1-280 characters.
MIN_LEN = 1
MAX_LEN = 280

# Where the entry is written.
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The 2026 object this placard explains; the line must name it so it reads
# as a real curatorial label about a specific artifact, not a vague category.
OBJECT_NAME = "Toilet Paper"


def validate(line):
    """Check `line` against every entry rule. Returns a list of problems
    (empty when the line is valid) so all failures are reported at once
    instead of one at a time."""
    problems = []
    if not line:
        problems.append("line is empty")
    elif not line.strip():
        problems.append("line is whitespace-only")
    if not MIN_LEN <= len(line) <= MAX_LEN:
        problems.append(
            f"line is {len(line)} characters, must be {MIN_LEN}-{MAX_LEN}"
        )
    # The placard is a single sentence: no newlines anywhere inside it.
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line with no newlines")
    if line and not line.endswith("."):
        problems.append("line must end with a period")
    if OBJECT_NAME not in line:
        problems.append(f"line must name the 2026 object it explains ({OBJECT_NAME!r})")
    return problems


def write_entry(line):
    """Write `line` to OUTPUT_PATH as explicit UTF-8, then verify the file
    byte for byte: read the raw bytes back, decode them as UTF-8, and
    require the result to equal the line exactly."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(OUTPUT_PATH, "rb") as f:
        written_bytes = f.read()
    if written_bytes != line.encode("utf-8"):
        raise ValueError(
            f"written {OUTPUT_PATH} does not match the line byte for byte "
            f"({len(written_bytes)} bytes on disk, "
            f"{len(line.encode('utf-8'))} bytes expected)"
        )
    # Decode check: the file must be valid UTF-8 that round-trips to the line.
    if written_bytes.decode("utf-8") != line:
        raise ValueError(f"written {OUTPUT_PATH} does not decode to the line")


def main():
    problems = validate(LINE)
    if problems:
        print("ERROR: entry line failed validation:", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1
    try:
        write_entry(LINE)
    except (OSError, ValueError) as exc:
        print(f"ERROR: could not write entry: {exc}", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
