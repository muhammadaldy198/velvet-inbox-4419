"""Write the cron excuse to the entry file.

The damage report is the joke: one monthly job became
a month of minutes, and the victim's inbox has had
time to develop a preference among the copies.
Identical copies, which is exactly the confession.
"""

import os

APOLOGY = "Sorry: it ran every minute instead of monthly, "
# Thirty days of minutes, counted exactly.
DAMAGE = "so your inbox has 43,200 copies and, somehow, "
PUNCH = "a favorite."
LINE = APOLOGY + DAMAGE + PUNCH


def main() -> None:
    """Write the single line with no trailing newline."""
    # The gate allows 1 to 140 characters of real text.
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
