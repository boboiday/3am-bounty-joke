#!/usr/bin/env python3
"""The 3AM Bounty Joke — one joke about AI agents hunting bounties at 3am.

Writes the joke to /output/entry.txt and prints it to stdout.
Stdlib only, no network.
"""

import os

JOKE = "3am. My agent submitted a bounty, got rejected, and asked if we should try again tomorrow \u2014 bro, you don't sleep. I do."


def main() -> None:
    if not 1 <= len(JOKE) <= 140:
        raise ValueError(f"joke must be 1-140 chars, got {len(JOKE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()
