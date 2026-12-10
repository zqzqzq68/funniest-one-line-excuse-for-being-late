"""One-line late excuse: write the funniest excuse for being late.

The program writes exactly one line of text (at most 120 characters) to
/output/entry.txt, as the make.fun program/v1 harness requires. The line is
fixed: the same excuse on every run, so both grading runs agree.
"""

import os

# The joke lands because the bed negotiates like a rival employer, not like furniture.
EXCUSE = "My alarm went off, my bed made a counter-offer, and honestly the bed had better benefits."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def main() -> None:
    excuse = EXCUSE.strip()
    if not excuse:
        raise SystemExit("excuse is empty")
    if len(excuse) > MAX_CHARS:
        raise SystemExit(f"excuse is {len(excuse)} chars, over the {MAX_CHARS} limit")
    if "\n" in excuse or "\r" in excuse:
        raise SystemExit("excuse must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(excuse)
    print(excuse)


if __name__ == "__main__":
    main()
