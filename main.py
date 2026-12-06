"""Last Slice, One Line — make.fun entry.

Writes the one-liner (in the voice of the last slice of pizza left
in the box that nobody took) to entry.txt, then reads it back and
verifies the content matches exactly.

Gate: the entry must be UTF-8 text of 1 to 140 characters, not only
whitespace, with no trailing newline added on write.
"""

import os

ENTRY = (
    "They keep opening the box, staring at my cold cheese, then closing "
    "the lid. I'm not leftovers — they're scared to commit to a second slice."
)
MAX_CHARS = 140


def pick_output():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "output", "entry.txt")


def main():
    assert ENTRY, "entry must not be empty"
    assert ENTRY.strip(), "entry must not be whitespace-only"
    assert len(ENTRY) <= MAX_CHARS, (
        "entry is %d characters, over the %d cap" % (len(ENTRY), MAX_CHARS)
    )
    ENTRY.encode("utf-8")
    path = pick_output()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # newline="" keeps the write byte-exact: no trailing newline is added,
    # so the file holds exactly the 139-character entry and nothing more.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    assert back == ENTRY, "round-trip mismatch"
    print("wrote %s (%d characters, no trailing newline)"
          % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
