#! /usr/bin/env python3
"""
Given a file with (decimal) integers, one per line, determine and print the
integers within the range of numbers contained in the file that are missing.
"""

from sys import argv, exit


def missing(numbers):
    numbers = set(numbers)
    if not numbers:
        return []
    return sorted(set(range(min(numbers), max(numbers) + 1)) - numbers)


def main():
    if len(argv) < 2:
        exit(f"usage: {argv[0]} FILE")
    with open(argv[1], encoding="utf-8") as f:
        numbers = [int(line) for line in f if line.strip()]
    for n in missing(numbers):
        print(n)


if __name__ == "__main__":
    main()
