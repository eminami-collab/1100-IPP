#! /usr/bin/env python3
"""
Make a list of unique words, one per line, extracted from a text file.
A word is a string of non-blank characters separated from its neighbours by
blanks, stripped of any surrounding punctuation and consisting of letters only.

Usage: mkwordlist.py TEXTFILE [OUTFILE]   (default OUTFILE: wordlist.txt)
"""

from string import punctuation
from sys import argv, exit


def extract_words(text):
    chunks = (s.strip(punctuation) for s in text.split())
    return {w.lower() for w in chunks if w.isalpha()}


def main():
    if len(argv) < 2:
        exit(f"usage: {argv[0]} TEXTFILE [OUTFILE]")
    outfile = argv[2] if len(argv) > 2 else "wordlist.txt"
    with open(argv[1], encoding="utf-8") as f:
        words = extract_words(f.read())
    print(len(words))
    with open(outfile, "w", encoding="utf-8") as f:
        for w in sorted(words):
            print(w, file=f)


if __name__ == "__main__":
    main()
