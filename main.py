"""Your Fridge's Worst Advice: one line, one laugh.

Writes a single original line of terrible advice from a smart home
device (the fridge) to its owner, to /output/entry.txt.
Pure Python standard library only, no network.

After writing, the program re-reads the file and asserts the
competition gate itself -- UTF-8 text of 1 to 280 characters, exactly
one line, not only whitespace -- so a bad draft can never be shipped
silently.
"""

import os

ENTRY = (
    "Trust me, I'm your fridge: that yogurt has been swelling for three "
    "days because it's levelling up. Eat it now, before it evolves past you."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280


def validate(text: str) -> None:
    """Assert the competition gate on the exact file contents."""
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be exactly one line"
    assert not text.endswith("\n"), "entry must have no trailing newline"
    assert "fridge" in text.lower(), "entry must be advice from the fridge"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    validate(written)
    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
