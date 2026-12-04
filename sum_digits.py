#! /usr/bin/env python3
"""
For every command-line argument that is a non-negative integer, print the
sum of its decimal digits.
"""

from sys import argv, exit


def sum_digits(number):
    total = 0
    while number:
        total += number % 10
        number //= 10
    return total


def main():
    if len(argv) < 2:
        exit(f"{argv[0]}: provide at least one argument - a number")
    for arg in argv[1:]:
        if not arg.isdigit():
            print(f"{arg}: not a non-negative integer")
            continue
        print(f"{arg}: {sum_digits(int(arg))}")


if __name__ == "__main__":
    main()
