"""Taste of Home: One Line, One Trick.

Writes a single home recipe line -- a dish and the one trick that
makes it taste like home -- to /output/entry.txt.
Python 3.13 standard library only, deterministic, no network.
"""

import os

ENTRY_LINE = (
    "Grandma's roast chicken tastes of home because she bastes it "
    "with buttered pan drippings every ten minutes, then guards the "
    "crackling skin with the carving fork and calls it the cook's tax."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(line):
    """Check the line meets the gate: 1-200 chars, not only whitespace."""
    if not isinstance(line, str):
        raise TypeError("entry line must be a string")
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")
    if len(line) < MIN_LENGTH or len(line) > MAX_LENGTH:
        raise ValueError(
            "entry line must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
    return line


def main():
    line = validate(ENTRY_LINE)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    return output_path


if __name__ == "__main__":
    main()
