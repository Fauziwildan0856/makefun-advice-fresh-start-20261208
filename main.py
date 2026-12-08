"""One-line advice for a fresh start.

Writes a single 114-character advice line to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

The line works because it turns an abstract fresh start into one
concrete, tonight-doable action: set the alarm, place the shoes,
and let tomorrow begin with a step instead of a decision.
"""

import os

ENTRY = (
    "Set one alarm and put your shoes by the door — tomorrow, "
    "a fresh start is just stepping into them and walking out."
)

MIN_LENGTH = 1
MAX_LENGTH = 120


def main():
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(ENTRY) <= MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(ENTRY))
        )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
