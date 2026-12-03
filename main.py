"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's honest one-line review of its human to /output/entry.txt.
The line is a review in the cat's own voice: it praises the heated laptop
bed, docks a star for the closed doors, then admits the human does own
the house -- the twist lands on the cat having checked.
"""

# The review: 110 characters, one line, no trailing newline in the file.
LINE = (
    "Five stars for the warm laptop bed; one star off \u2014 "
    "he closes doors like he owns the house. He does. I checked."
)


def validate(line: str) -> str:
    """The sealed gate needs UTF-8 text of 1 to 120 chars, not only whitespace."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line is {len(line)} chars, must be 1-120")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def main() -> None:
    """Write the validated review to /output/entry.txt, creating /output."""
    import os

    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
