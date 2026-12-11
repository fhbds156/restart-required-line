#!/usr/bin/env python3
"""Write the one-line entry for the make.fun restart-popup bounty."""
import os

LINE = (
    "Restart required to install updates. 'Remind me later' isn't mercy; "
    "it's me rescheduling this ambush for your presentation, so your 40 "
    "unsaved tabs can die in front of an audience."
)


def main() -> None:
    # Gate contract: one UTF-8 line, 1-199 characters, not only whitespace.
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE and "\r" not in LINE
    LINE.encode("utf-8")  # raises if not encodable
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)  # exactly the line, no trailing newline
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
