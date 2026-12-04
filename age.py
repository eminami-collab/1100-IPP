#! /usr/bin/env python3
"""
Classify a person by age, given as a command-line argument:
baby, child, adult, or an impossible value.
"""

from sys import argv, exit


def classify(age):
    if age < 0:
        return "Incorrect age"
    if age <= 1:
        return "Baby"
    if age < 18:
        return "Child"
    if age < 120:
        return "Adult"
    return "People don't live that long"


def main():
    try:
        age = float(argv[1])
    except (IndexError, ValueError):
        exit(f"{argv[0]}: give the age (a number) as an argument")
    print(classify(age))


if __name__ == "__main__":
    main()
