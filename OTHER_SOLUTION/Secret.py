"""
The user is supposed to gues "secret" number--an intiger between 1 and 100. After each guess, read with 'input()', the program tells whether the "secret" is greater or smaller than the guess. When the guess is correct, the program congratules and prints the number of guesses the user took.
"""

Secret = 42
print("Guess the secret number! An integer between 1 and 100.")

guess = 0
turns = 0

while True:
    guess = int(input("Your guess: "))
    if guess > Secret:
        print("guess was too large")
        turns += 1
    elif guess < Secret:
        print("guess was too small")
        turns += 1
    else:
        print("Congratule you guessed correct number!")
        print(turns)
        break
