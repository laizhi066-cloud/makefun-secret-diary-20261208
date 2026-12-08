"""Secret Diary entry: one sentence, written to /output/entry.txt."""
from pathlib import Path

# 158 chars, single sentence.
ENTRY = 'My boss asks me to "make it pop" twelve times a day, then approves the first draft every time, so I have stopped designing and started renaming the same file.'



def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
