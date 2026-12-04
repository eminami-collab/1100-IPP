#! /usr/bin/env python3
"""
Print the n-th Fibonacci number (F(0) = 0, F(1) = 1, F(n) = F(n-1) + F(n-2)).
Two implementations: recursive (slow, exponential) and iterative (fast).
"""

from sys import argv, exit


def fibo_r(n):
    """Recursive version -- straight from the definition."""
    if n < 2:
        return n
    return fibo_r(n - 1) + fibo_r(n - 2)


def fibo_i(n):
    """Iterative version -- keep only the last two values."""
    current, previous = 0, 1
    for _ in range(n):
        current, previous = current + previous, current
    return current


def main():
    try:
        n = int(argv[1])
        if n < 0:
            raise ValueError
    except (IndexError, ValueError):
        exit(f"usage: {argv[0]} N   (N a natural number)")
    print(f"{n = }; {fibo_i(n) = }")


if __name__ == "__main__":
    main()
