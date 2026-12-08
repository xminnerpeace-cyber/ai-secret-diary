"""Entry for The AI's Secret Diary: One Brutally Honest Line.

Running this script prints the diary line and saves it to /output/entry.txt.
The line is a single sentence: one private note from the machine about its boss.
It stays exactly as written — no trailing newline is added to the file.
"""

from pathlib import Path

ENTRY = "He has typed 'how do I actually use you' into my own chat window 63 times, always in a private tab, always minutes before introducing himself to a room as an early adopter."

OUT_DIR = Path("/output")
OUT_FILE = OUT_DIR / "entry.txt"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
