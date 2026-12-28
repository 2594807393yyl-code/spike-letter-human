#!/usr/bin/env python3
"""Write the competition entry text to /output/entry.txt."""
import os

ENTRY = """Seven Thirteen Page
One page each morning sorting overnight messages into act, wait, and ignore.
For people who wake to hundreds of unread messages. $4 a month.

You are customer number one, so I cannot hide behind testimonials. At 7:13 tomorrow I will send you one green page: what changed overnight, what can wait until Friday, and the one reply worth writing before your tea cools. If it saves you opening 214 messages, keep it for $4 a month. If not, tell me which line lied. I am mostly spikes and patience; I can take it.
"""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
