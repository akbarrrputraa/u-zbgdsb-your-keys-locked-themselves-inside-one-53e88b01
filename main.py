"""Your Keys Locked Themselves Inside - One-Sentence Excuse.

make.fun bounty entry: writes exactly one sentence of 200 characters
or fewer, in the keys' own first-person voice, as their excuse for
locking themselves inside and leaving you at the door.

Stdlib only. Fully deterministic: the same sentence is written every run.
"""

import os

# Final sentence: the failed jingle from the coat pocket as the alibi,
# the latch as the specific culprit, and the spare key under the mat
# getting its long-awaited promotion as the closing turn.
LINE = (
    "We tried to jingle a warning from your coat pocket, but the "
    "latch beat us, and frankly the spare key under the mat has "
    "been waiting years for this promotion."
)


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if "\n" in text:
        raise ValueError("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
