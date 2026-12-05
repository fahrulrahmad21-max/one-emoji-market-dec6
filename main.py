"""Entry for "One Emoji for the Market Today".

Writes one line of text to /output/entry.txt holding exactly one
emoji and nothing else: the sharpest read on the market today.
The gate accepts 1 to 280 characters.
"""

LINE = "\U0001f3a2"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
