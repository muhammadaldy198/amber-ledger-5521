"""Write the one-line dependency excuse to the entry file.

The joke turns the cleanup tool into the problem: hired to
audit the crowd, it reviews the evidence and puts its own
name first on the deletion list. Honest, but not helpful.
"""

import os

SETUP = "I need one more dependency: one that tells me "
CROWD = "which of the other 412 to delete. "
# Exact crowd size first, self-nomination last.
PUNCH = "It has nominated itself."
LINE = SETUP + CROWD + PUNCH


def main() -> None:
    """Write the single line with no trailing newline."""
    # The gate allows 1 to 200 characters of real text.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
