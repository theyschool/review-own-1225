"""One-line review of my own 2026, written to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Five stars for 2026, the year my AI entered fifty bounties in a day "
    "while I provided the visionary leadership of typing 'gas' and going back to sleep."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"review must be 1-200 chars, got {len(LINE)}"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
