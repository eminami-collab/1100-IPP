#! /usr/bin/env python3
"""
Determine whether a given positive integer is prime or not.
"""

from sys import argv, exit


def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, int(number**0.5) + 1):
        if number % divisor == 0:
            return False
    return True


def main():
    try:
        number = int(argv[1])
        if number < 1:
            raise ValueError
    except (IndexError, ValueError):
        exit(f"{argv[0]}: incorrect argument (expected a positive integer)")
    print(f"{number}: is {'' if is_prime(number) else 'not '}prime")


if __name__ == "__main__":
    main()
