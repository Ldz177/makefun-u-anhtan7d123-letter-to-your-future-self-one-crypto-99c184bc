"""Letter to Your Future Self: One Crypto Lesson.

Writes a single short letter to /output/entry.txt.
Deterministic: no time, no randomness, no network, stdlib only.
"""

import os

LETTER = (
    "Dear future me, my grandfather's funeral was on a Saturday, and I "
    "checked the price in the parking lot while everyone else was hugging. "
    "The coin was up 9%. I remember the green number better than I remember "
    "the eulogy, and that is the worst sentence I have ever written. I sold "
    "everything the next morning, not because the market was wrong, but "
    "because I was. Some rooms don't get a phone. Keep it that way. "
    "\u2014 Me"
)


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
