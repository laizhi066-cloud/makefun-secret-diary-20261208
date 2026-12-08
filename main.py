"""The AI's Secret Diary: One Brutally Honest Line: writes one line to /output/entry.txt."""

import os

# 158 characters, one line.
TEXT = "My boss asks me to \"make it pop\" twelve times a day, then approves the first draft every time, so I have stopped designing and started renaming the same file."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
