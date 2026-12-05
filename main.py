"""Entry for "One Emoji for the Market Today".

Writes one line of text to /output/entry.txt holding exactly one
emoji and nothing else: the sharpest read on the market today, after
a week that swung from a $61,500 top to a $50,990 low and back. The
gate accepts 1 to 280 characters of UTF-8 text, so the emoji is
length-checked before it is written, and no newline is added.
"""

# The market this week: a roller coaster. One emoji, nothing else.
ROLLER_COASTER = "\U0001f3a2"

LINE = ROLLER_COASTER

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry text must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    assert LINE == ROLLER_COASTER, "entry must be exactly one emoji"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
