#!/usr/bin/env python3
"""Write the missing-meeting excuse to /output/entry.txt.

The scene: the employee walks past the glass-walled meeting room,
waves at the boss inside -- twice -- and only later realises the
empty chair at that table was theirs. The excuse is addressed to
the boss, sayable out loud in one breath, and the twist lands on
the final two words with nothing explained after them.
"""

import os

# Intent: keep the wave cheerful and the realisation late -- "empty
# chair" is the punch, so the sentence ends there and never explains
# that the chair was waiting for the speaker.
LINE = (
    "Sorry, I waved at you through the glass wall twice before "
    "realizing I was the empty chair."
)


def main() -> None:
    if not 1 <= len(LINE) <= 150 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be one non-empty line of 1-150 characters")
    if len(LINE.split()) > 20:
        raise ValueError("entry line must be at most 20 words")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
