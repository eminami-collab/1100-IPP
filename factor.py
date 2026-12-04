#! /usr/bin/env python3
"""
Reproduce the functionality of the system-provided 'factor' utility:
print the prime factors of each integer given on the command line.
"""

from sys import argv


def factor(number):
    """Return the prime factors of number in ascending order ([] for 1)."""
    factors = []
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            factors.append(divisor)
            number //= divisor
        divisor += 1
    if number > 1:          # what is left is itself prime
        factors.append(number)
    return factors


def main():
    for arg in argv[1:]:
        try:
            number = int(arg)
            if number < 1:
                raise ValueError
        except ValueError:
            print(f"{argv[0]}: '{arg}' is not a valid positive integer")
            continue
        print(f"{arg}:", *factor(number))


if __name__ == "__main__":
    main()
