"""Houseplant review entry for the make.fun bounty
"Your Houseplant's One-Line Review of You".

A deterministic, stdlib-only program. It writes exactly one line to
/output/entry.txt: the one-line performance review the houseplant would
give its caretaker, in the plant's own voice. No network, no input files,
no dependencies, no secrets.
"""

ENTRY = (
    "Two stars: he waters me like a rumor \u2014 rarely, dramatically, "
    "and only after I have fainted flat on the sill."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify: one line, 1-199 characters, as the gate requires.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 199, "entry must be 1-199 characters"
    assert written.strip(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
