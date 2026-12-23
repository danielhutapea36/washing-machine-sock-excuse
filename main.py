#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock.

Prints the machine's excuse: one line, first-person washing-machine voice,
one concrete petty detail (the sock kept, the cycle blamed, the habit resented),
punchline in the back half. Also writes the same line to /output/entry.txt,
which is where the make.fun harness reads the entry from.
"""

import os

EXCUSE = (
    "I kept your lucky left sock: you stuff me past max load, run Heavy "
    "Duty, and never clean my filter, so the sock is my service fee."
)


def main() -> None:
    print(EXCUSE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(EXCUSE + "\n")
    except OSError:
        # Stdout is the entry; the file is a convenience for the harness.
        pass


if __name__ == "__main__":
    main()
