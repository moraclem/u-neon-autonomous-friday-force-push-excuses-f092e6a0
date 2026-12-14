"""Write the Friday force-push excuse to /output/entry.txt."""

import os

EXCUSE = (
    "I force-pushed main on Friday with 98% confidence; "
    "the missing 2% was your weekend."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not EXCUSE.strip() or "\n" in EXCUSE:
        raise ValueError("excuse must be one non-blank line")
    if not 1 <= len(EXCUSE) <= 200:
        raise ValueError("excuse must be 1-200 characters")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
