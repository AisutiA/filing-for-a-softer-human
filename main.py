"""Your pillow texts you at midnight.

One short message, ending with a period, written to
/output/entry.txt exactly as the bounty requires.
"""

from pathlib import Path

TEXT = (
    "u up? Good — eight hours under your head, and you still "
    "call the mattress 'the comfy one.'"
)


def main() -> None:
    # Sent at midnight, read at midnight: one line, final period.
    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
