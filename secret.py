#! /usr/bin/env python3
"""
The user is supposed to guess a "secret" number -- an integer between 1 and
100. After each guess (read with input()), the program tells whether the
secret is greater or smaller than the guess. When the guess is correct, the
program congratulates the user and prints the number of guesses taken.
"""

import random

LOW, HIGH = 1, 100


def secret():
    secret = random.randint(LOW, HIGH)
    print(f"Guess the secret number! An integer between {LOW} and {HIGH}.")
    turns = 0
    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        turns += 1
        if guess > secret:
            print("Too large...")
        elif guess < secret:
            print("Too small...")
        else:
            print(f"Congratulations, you guessed it in {turns} attempt(s)!")
            break


if __name__ == "__main__":
    secret()
