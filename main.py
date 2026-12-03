"""Drama Queen Houseplant — make.fun entry.

Entry program for make.fun's "Drama Queen Houseplant" bounty
(u-adzinsyariif-drama-queen-houseplant-8e43dba3). A houseplant that
has not been watered speaks one dramatic, funny line of complaint,
and the program writes it to /output/entry.txt.

The complaint is fixed text of 119 characters. Nothing is read,
nothing is fetched, nothing varies: the program is deterministic
and every run writes the same single line.
"""

import os

COMPLAINT = (
    "Three weeks without water, and you watered the plastic cactus "
    "instead \u2014 I am done photosynthesizing for this household."
)

OUTPUT = "/output/entry.txt"


def emit() -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        # Exactly one line, 119 characters, no trailing newline.
        stream.write(COMPLAINT)


if __name__ == "__main__":
    emit()
