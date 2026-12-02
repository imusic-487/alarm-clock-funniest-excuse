#!/usr/bin/env python3
"""Write the alarm clock's funniest excuse to /output/entry.txt.

The entry is a single line spoken by the clock itself, at most
100 characters (this one is 74).
"""

import os

ENTRY = "I rang. You groaned, hit me, and I decided we were both better off asleep."


def get_entry():
    """Return the clock's excuse, exactly as it goes to the judge."""
    return ENTRY


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(get_entry())


if __name__ == "__main__":
    main()
