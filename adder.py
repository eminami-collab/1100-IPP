#! /usr/bin/env python3
"""
Add together numbers typed by the user (read with input()) and, after each
number, print the current value of the sum. If what the user typed is not a
number, print a warning and continue. If the user types Q or q, the program
terminates.
"""


def main():
    total = 0.0
    while True:
        entry = input("Enter a number (or 'Q' to quit): ").strip()
        if entry.lower() == "q":
            print("Goodbye!")
            break
        try:
            total += float(entry)
        except ValueError:
            print(f"Warning: '{entry}' is not a number")
            continue
        print(total)


if __name__ == "__main__":
    main()
