#!/usr/bin/env python3
"""One Line, One Laugh: Roast Your Fridge.

Writes a single roast line about the author's fridge to /output/entry.txt.

The line is fixed and deterministic: the same bytes on every run, no
network, no randomness, no input. It roasts one specific, recognisable
detail (the freezer's ancient bag of peas) and pays off with a twist in
the last few words.
"""

# The roast: one line, at most 200 characters, nothing else.
ROAST = (
    "My fridge hums all night like it is guarding state secrets, "
    "but the only thing it has ever preserved is a bag of peas from 2019."
)

def main() -> None:
    """Write the roast to /output/entry.txt, exactly one line."""
    import os

    # Gate: 1 to 200 characters, not only whitespace, single line.
    line = ROAST.strip()
    assert 1 <= len(line) <= 200, "roast must be 1-200 characters"
    assert "\n" not in line, "roast must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
