"""
In a 'words' files (a word per line) find all palindromes of length at least 7. Consider only words that consits of letters, and case-insensitive. 
"""

from sys import argv
MINL = 7

with open(argv[1]) as f:
    words = (line.strip('\n').lower() for line in f)
    palindromes = (w for w in words if len(w)>=MINL and w[::-1]==w)
    for w in palindormes:
        print(w)
