"""Make.fun entry: "One Word for Your Wi-Fi Speed Right Now".

The word is "Geological": slow Wi-Fi reframed as geological time, with
the note ("My pages arrive by fossil record.") doubling down on the
fossil image instead of a generic buffering complaint. Escalation
mechanism -- the payoff is earned by the word choice, and the line is
specific and concrete where most entries will just say "still loading".
"""

import os

WORD = "Geological"
NOTE = "My pages arrive by fossil record."


def build_entry():
    """Assemble the one-word verdict plus its note as a single line."""
    return f"{WORD}. {NOTE}"


def validate_line(line):
    """The bounty gate allows a single line of 1-180 characters."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry length {len(line)} outside 1-180 chars")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def write_entry(line):
    """Write the finished line to $OUTPUT_DIR/entry.txt."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


def main():
    write_entry(validate_line(build_entry()))


if __name__ == "__main__":
    main()
