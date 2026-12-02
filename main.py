"""Last words of a phone battery at 1%.

Writes the single dying line to /output/entry.txt for the grader.
The line is 90 characters: one line, no trailing newline.
"""

import os

LINE = "Tell the group chat I died doing what I loved: ignoring the low-battery warning since 20%."


def main() -> None:
    # Gate: /output/entry.txt must be 1-200 chars of UTF-8 text, one line.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
