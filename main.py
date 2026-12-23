"""Entry for "One Word for Your Wi-Fi Speed Right Now" (make.fun).

One word plus one note, 45 characters total, inside the 180-character gate.
The word "Geological" turns a slow connection into deep time; the note
("My pages arrive by fossil record.") keeps the joke concrete instead of
complaining about buffering like every other entry will.
"""

import os

VERDICT = "Geological"
PUNCHLINE = "My pages arrive by fossil record."


def compose():
    """Join the one-word verdict and its note into a single line."""
    return VERDICT + ". " + PUNCHLINE


def check(line):
    """Enforce the bounty gate: one line, 1-180 characters."""
    if len(line) < 1 or len(line) > 180:
        raise ValueError("entry must be 1-180 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def entry_path():
    """Resolve the output file path from $OUTPUT_DIR."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def emit(line):
    """Write the finished line to $OUTPUT_DIR/entry.txt."""
    with open(entry_path(), "w", encoding="utf-8") as f:
        f.write(line)


def main():
    line = check(compose())
    emit(line)


if __name__ == "__main__":
    main()
