#! /usr/bin/env python3
"""
Find all pairs of "mirror words" in a words file (one word per line):
each word of a pair equals the other one reversed (e.g. stressed/desserts),
but palindromes don't count.
Ignore words that contain non-letters. Ignore case differences.
Output each pair once only. Require a minimum word length.
"""

from sys import argv, exit

MINL = 4


def mirror_pairs(words, minl=MINL):
    """Return a sorted list of (word, reversed_word) pairs, each pair once."""
    wordset = {w.lower() for w in words if len(w) >= minl and w.isalpha()}
    pairs = []
    for w in wordset:
        r = w[::-1]
        if w < r and r in wordset:      # w < r skips palindromes and repeats
            pairs.append((w, r))
    return sorted(pairs)


def main():
    if len(argv) < 2:
        exit(f"usage: {argv[0]} WORDFILE")
    with open(argv[1], encoding="utf-8") as f:
        words = (line.strip() for line in f)
        for w, r in mirror_pairs(words):
            print(w, r)


if __name__ == "__main__":
    main()
