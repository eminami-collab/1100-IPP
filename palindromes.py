#! /usr/bin/env python3
"""
In a 'words' file (a word per line) find all palindromes of length at least 7.
Consider only words that consist of letters, case-insensitively.
"""

from sys import argv, exit

MINL = 7


def is_palindrome(word):
    return word == word[::-1]


def main():
    if len(argv) < 2:
        exit(f"usage: {argv[0]} WORDFILE")
    with open(argv[1], encoding="utf-8") as f:
        words = (line.strip().lower() for line in f)
        for w in words:
            if len(w) >= MINL and w.isalpha() and is_palindrome(w):
                print(w)


if __name__ == "__main__":
    main()
