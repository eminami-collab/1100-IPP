#! /usr/bin/env python3
"""
Print the factorial of every natural number given on the command line.
Two implementations: recursive and iterative.
"""

from sys import argv


def factorial_r(number):
    """Recursive: n! = n * (n-1)!, with 0! = 1! = 1."""
    if number < 2:
        return 1
    return number * factorial_r(number - 1)


def factorial_i(number):
    """Iterative: multiply 2 * 3 * ... * n (the empty product is 1)."""
    result = 1
    for k in range(2, number + 1):
        result *= k
    return result


def main():
    for arg in argv[1:]:
        try:
            number = int(arg)
            if number < 0:
                raise ValueError
        except ValueError:
            print(f"{arg}: not a valid natural number")
            continue
        print(f"{arg}: {factorial_i(number)}")


if __name__ == "__main__":
    main()
