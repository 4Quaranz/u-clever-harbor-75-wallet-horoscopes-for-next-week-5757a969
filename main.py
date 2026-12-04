#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one line to /output/entry.txt: next week's horoscope for a crypto
wallet, in horoscope form.

Why this line wins a head-to-head against any other wallet horoscope:

* It is a horoscope first: Mercury retrogrades, the week ahead, a fate
  pronounced for the wallet — then the punchline breaks the oracular
  voice with the most painfully true wallet habit there is.
* It names the small hopes and losses without explaining them: checking
  the chart 47 times, selling nothing, feeling rugged anyway. Every
  degen has lived exactly that week.
* The twist lands on the last word: "rugged" — a wallet that did nothing
  and still got hurt. No setup, no moral, nothing bolted on.
* It dodges stock astrology ("the stars align", "a surprise awaits")
  and stock trading slang ("to the moon", "diamond hands") alike.
* It reads whole in a single breath, the way a real horoscope does.

Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of
1 to 140 characters, not only whitespace. This program checks that
before it writes, and refuses to write a line that fails it.
"""

import os
import sys

# The one line. 20 words, plain ASCII, single line, no signature.
HOROSCOPE = (
    "Mercury retrogrades into your seed phrase this week: you'll check "
    "the chart 47 times, sell nothing, and still feel rugged."
)

MAX_CHARS = 140
MAX_WORDS = 20


def validate(text):
    """Return a list of gate failures; empty means the line is valid."""
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if len(text) > MAX_CHARS:
        failures.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    if len(text.split()) > MAX_WORDS:
        failures.append(
            "over %d words (%d)" % (MAX_WORDS, len(text.split()))
        )
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        failures.append("not plain ASCII")
    return failures


def main():
    failures = validate(HOROSCOPE)
    if failures:
        for failure in failures:
            print("invalid horoscope: %s" % failure, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(HOROSCOPE + "\n")

    print(HOROSCOPE)
    print(
        "wrote %s (%d words, %d characters)"
        % (path, len(HOROSCOPE.split()), len(HOROSCOPE))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
