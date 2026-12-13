"""One-line Yelp review, written by the character being controlled.

The grievance: my player skipped the cutscene where I explain who I am,
then devoted the better part of an hour to my eyebrows. I have a tragic
past, a sworn enemy, and now extremely symmetrical eyebrows.
"""

import os

REVIEW = (
    "★☆☆☆☆ One star. He skipped my tragic-backstory cutscene, "
    "then spent 40 minutes in the character creator perfecting my "
    "eyebrows. My village's killer remains unknown, but these brows "
    "are flawless."
)


def write_review() -> str:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    return target


if __name__ == "__main__":
    path = write_review()
    print(REVIEW)
    print(f"{len(REVIEW)} characters -> {path}")
