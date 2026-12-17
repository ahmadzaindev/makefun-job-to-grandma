"""Explain Your Job to Grandma in One Line (at most 25 words).

Five one-sentence explanations of a modern job are scored against the
published judge brief: plain words Grandma gets with a laugh built in,
a kitchen-table comparison she already knows, originality, and economy
(no jargon, job still recognisable). Winner goes to entry.txt
(gate: 1-200 characters, one sentence, <= 25 words).
"""

import os

# (line, laugh, relatability, originality) -- hand-rated 0..10.
CANDIDATES = [
    (
        "Grandma, I teach a very fast parrot made of electricity to "
        "answer people's letters, then scold it when it lies.",
        9, 10, 9,
    ),
    (
        "Grandma, I argue with a computer all day until it stops "
        "putting the shop's shelves in the wrong order.",
        7, 8, 7,
    ),
    (
        "Grandma, strangers pay me to watch their holiday photos "
        "before the whole village is allowed to see them.",
        8, 9, 8,
    ),
    (
        "Grandma, I write instruction notes for a robot butler who "
        "takes everything far too literally.",
        8, 8, 8,
    ),
    (
        "Grandma, I am the neighbour everyone calls when the "
        "television shows words instead of the news.",
        7, 9, 6,
    ),
]

MAX_CHARS = 200
MAX_WORDS = 25


def score(candidate):
    """Laugh first, then the comparison Grandma already knows."""
    line, laugh, relatable, original = candidate
    words = len(line.split())
    if words > MAX_WORDS or not 1 <= len(line) <= MAX_CHARS:
        return -1.0
    if line.count(".") != 1:  # exactly one sentence
        return -1.0
    economy = 10.0 - words / 5.0
    return laugh * 4 + relatable * 3 + original * 2 + economy


def main():
    # Deterministic: exact score ties go to the shorter line.
    winner = max(CANDIDATES, key=lambda c: (score(c), -len(c[0])))[0]
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(winner)
    print(f"({len(winner)} chars, {len(winner.split())} words)")


if __name__ == "__main__":
    main()
