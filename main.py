#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry (program/v1).

Writes one plain-text sentence, an unpopular food opinion that could
spark an argument at any dinner table, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line is chosen in-session from five contrasting concepts I
authored against the judge's five criteria (a real single-sentence
unpopular food opinion; wit that lands out loud; originality, not a
reheated take; relatability — everyone at the table has a stake;
brevity). The scoring below is the selection logic; the winner is
written verbatim, deterministically.
"""

import os
import sys

# (line, scores per judge criterion 1-5, each 0-5)
CANDIDATES = [
    (
        "Dessert is not a course, it is an apology for a dinner "
        "that ran out of ideas halfway through the main.",
        # Concept A — dessert is an apology: attacks a whole course
        # everyone defends, with a sharp turn ("apology ... ran out
        # of ideas"). Universal stake, fresh angle, lands out loud.
        [5, 5, 5, 5, 4],
    ),
    (
        "Mashed potatoes are just gravy delivery vehicles, and "
        "anyone who eats them plain is eating the packaging.",
        # Concept B — the packaging joke: concrete dish, visual
        # punchline. Tight, but a single dish carries a smaller
        # stake than a whole course, and food-as-vehicle gags are
        # a known move.
        [5, 5, 4, 5, 5],
    ),
    (
        "The person who insists on carving the roast at the table "
        "is not serving dinner, they are performing surgery for "
        "applause.",
        # Concept C — carving as surgery for applause: witty image,
        # but the ritual is narrow — many tables never carve at
        # the table, so fewer guests have a stake in it.
        [5, 4, 4, 4, 4],
    ),
    (
        "The best part of Thanksgiving dinner is the leftovers "
        "sandwich, which means the meal itself is just an "
        "overpriced rehearsal.",
        # Concept D — the meal is a rehearsal for the sandwich:
        # strong phrase, but Thanksgiving-only; tables outside
        # the US have no stake in it.
        [5, 4, 4, 3, 4],
    ),
    (
        "Salt is a crutch, and any cook who reaches for it before "
        "tasting is admitting they never learned to cook at all.",
        # Concept E — salt as a crutch: preachy rather than funny,
        # and the crutch metaphor is a familiar take, not a fresh one.
        [5, 3, 3, 4, 4],
    ),
]

WINNER = max(CANDIDATES, key=lambda c: sum(c[1]))[0]

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 180


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(text):
    """Mirror the sealed gate scorer: UTF-8, 1-180 chars, not blank.

    Plus the judge's first criterion enforced locally: the entry
    must be ONE sentence, so any internal sentence break (". "
    mid-text) is rejected, not just a line break.
    """
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    text.encode("utf-8")
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        raise ValueError(
            "entry is %d chars, gate requires %d-%d"
            % (len(text), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    body = text.rstrip(".")
    if ". " in body or "!" in body or "?" in body:
        raise ValueError("entry must be a single sentence")
    return text


def main():
    entry = validate(WINNER)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts every character.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    print("wrote %s (%d chars, %d words)" % (path, len(entry), len(entry.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
