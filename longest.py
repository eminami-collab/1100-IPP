#! /usr/bin/env python3
"""
In a text file determine the length of the longest lines and their content.
"""

from sys import argv, exit


def longest_lines(lines):
    """Return (max_length, list_of_lines_having_that_length)."""
    maxl = 0
    longest = []
    for line in lines:
        line = line.rstrip("\n")
        length = len(line)
        if length > maxl:
            maxl = length
            longest = [line]
        elif length == maxl:
            longest.append(line)
    return maxl, longest


def main():
    if len(argv) < 2:
        exit(f"usage: {argv[0]} FILE")
    with open(argv[1], encoding="utf-8") as f:
        maxl, longest = longest_lines(f)
    print(maxl)
    for line in longest:
        print(line)


if __name__ == "__main__":
    main()
