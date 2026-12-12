#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review entry: one review line.

The brief asks for a single line of at most 199 characters in a
dog's voice reviewing the person it lives with: the rating, the
complaint, and the thing it keeps coming back for, pinned to one
household detail. This version is the reserve walk-route line.
The route has two gates and the owner picks the far one so a
named witness, Mrs. Chen, can say "handsome" twice, and the dog
bows both times: two gates, two compliments, two bows, an
accounting of the detour that makes the owner's vanity
measurable. The four-star rating keeps the verdict warm; the
dog is not complaining about the longer walk, it is reporting
that the walk is staged for an audience of one neighbor, and
that it plays its part. The named witness turns a generic
stroll into a specific household ritual, and the double bow
gives the dog agency inside the owner's scheme rather than
leaving it a passive prop. It is held as the reserve because
its compliment-forward sweetness risks reading soft against
drier entries, while its countable structure makes it a sound
fallback if the main pick underperforms.
"""

LINE = (
    '4 stars: the park route has 2 gates; he picks the far one so '
    'Mrs. Chen can say "handsome" twice, and he bows both times for me.'
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
