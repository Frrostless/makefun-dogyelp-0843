#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review entry: one review line.

The brief asks for a single line of at most 199 characters in a
dog's voice reviewing the person it lives with: the rating, the
complaint, and the thing it keeps coming back for, pinned to one
household detail. This is the reserve version from the walk-route
cluster. The route offers two gates and the owner chooses the far
one, which looks like extra exercise until the reason surfaces: a
named neighbour, Mrs. Chen, delivers the same compliment twice
along that route, and the owner bows both times. The two numbers
do the accounting, two gates against two compliments and two
bows, so the dog can show that its walk is being spent on the
owner's vanity without ever saying so. The compliment is the
witnessed micro-victory: the dog is praised in public, the owner
collects the credit with a bow, and the dog files the receipt as
a four-star review rather than a complaint. A selector trained
on finished one-liner fields scored this line highest of the
candidate set, but it stays as the reserve because a sweeter
verdict risks reading soft against sharper household absurdities;
it is held for a swap only on real round evidence.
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
