"""
In a text determine the length of its longest lines and their content.
"""

from sys import argv

maxl = 0
longest = []

with open(argv[1]) as f:
    for line in f:
        line = line.strip('\n')
        l = len(line)
        if l == maxl:
            longest.append(line)
        elif l > maxl:
            maxl = l
            longest.clear()
            longest.append(line)

cdn (dokończ!)

