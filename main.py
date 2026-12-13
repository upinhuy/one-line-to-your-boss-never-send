"""One Line to Your Boss You'd Never Send.

Entry for the make.fun bounty
u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.

The program writes a single line — the thing you would say to your
boss if there were no consequences — to /output/entry.txt.
"""

import os

LINE = (
    "Love the all-hands slide, boss \u2014 funny how my idea only "
    "became brilliant once your name was on it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > 200:
        raise ValueError("entry must be 1-200 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
