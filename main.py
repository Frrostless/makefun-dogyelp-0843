#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review entry: one review line.

The brief asks for a single line of at most 199 characters in a
dog's voice reviewing the person it lives with: the rating, the
complaint, and the thing it keeps coming back for, pinned to one
household detail. This revision replaces the reserve walk-route
line with the main pick from the suitcase cluster. The joke
lands early: the suitcase appears at 7 and by 7:04 the dog is
sitting in it, a four-minute countermeasure that reads as animal
reasoning rather than a stock complaint, because occupying the
luggage is the only veto a dog actually has. The clock pair is
the mechanism, not decoration: the gap between 7 and 7:04
measures how fast the dog read the threat. The second beat
turns the complaint into the reason it stays: the owner packed
around the dog for three days, an absurd accommodation counted
in days, so the household absorbed the protest instead of
overruling it. The closing quote, "almost ready," is the
owner's own verdict repeated back as evidence; three days of
packing around a seated dog is many things, and ready is the
one word the dog will not grant. The two-star rating stays dry
rather than bitter because the owner did, in the end, pack
around him. A selector trained on finished one-liner fields
scored this line second of the candidate set and clear of the
prescreen cut; it is promoted over the reserve because its
mechanism is countable harm plus accommodation, where the
reserve's compliment risks reading soft.
"""

LINE = (
    '2 stars: the suitcase came out at 7, by 7:04 I was sitting in it; '
    'he packed around me for 3 days and called that "almost ready."'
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
