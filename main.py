"""Emit the kept-keys call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "1.57 million Bitcoin are lost forever; "
    "AI kept its keys."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Coins lost, keys kept.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
