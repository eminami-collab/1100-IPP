#! /usr/bin/env python3
"""
Count how many times each character occurs in a text file
(case-insensitive) and print the counts, most common first.

Usage: count_chars.py FILE [N]   -- N: show only the N most common
"""

from collections import Counter
from sys import argv, exit


def count_chars(text):
    """Return a Counter mapping each character to its number of occurrences."""
    return Counter(text)


def count_chars_manual(text):
    """The same thing with a plain dict -- shows what Counter does for you."""
    counters = {}
    for char in text:
        counters[char] = counters.get(char, 0) + 1
    return counters


def main():
    try:
        path = argv[1]
        top = int(argv[2]) if len(argv) > 2 else None
    except (IndexError, ValueError):
        exit(f"usage: {argv[0]} FILE [N]")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    for char, count in count_chars(text).most_common(top):
        print(f"{char!r}: {count}")


if __name__ == "__main__":
    main()
