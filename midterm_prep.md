# IPP2026 — Midterm Prep: 3 Predicted Coding Problems

These predictions come from the programs in this folder (`adder.py`, `age.py`, `count_chars.py`, `factor.py`, `factorial.py`, `fibo.py`, `longest.py`, `mirrorwords.py`, `missing_numbers.py`, `mkwordlist.py`, `palindromes.py`, `primes.py`, `secret.py`, `sum_digits.py`). They are the merged versions of the `lecture05`, `lecture06`, `lecture0600` and `Secret.py` exercises (see `README_solutions.md`).

## Why these three?

The 14 programs fall into three groups. Each group is a likely exam problem:

| Group | Programs | What they test | Predicted problem |
|---|---|---|---|
| **Interactive loops with `input()`** | `secret.py`, `adder.py` | `while True`, `break`/`continue`, `try`/`except ValueError`, counters, `if`/`elif`/`else` | **Problem 1:** guessing game (written from scratch or as fix-the-bugs) |
| **Math on command-line arguments** | `factorial.py`, `fibo.py`, `primes.py`, `factor.py`, `sum_digits.py` | `sys.argv`, `int()` validation, `for`/`range`, accumulators, recursion versus iteration | **Problem 2:** factorial and Fibonacci for every argument |
| **Text and file processing** | `longest.py`, `palindromes.py`, `mirrorwords.py`, `count_chars.py`, `mkwordlist.py`, `missing_numbers.py` | `with open(...)`, looping over lines, `strip`/`rstrip`, slicing `[::-1]`, lists, sets, dicts | **Problem 3:** longest lines in a file |

Several of the original lecture files were buggy (syntax errors, off-by-one errors, `argv[1]` written where `argv[1:]` was meant). So expect at least one "find and fix the bugs" task.

---

## Problem 1 — Guess the Secret Number (interactive loop)

### Problem statement

Write a program that picks a random integer from 1 to 100. The user then guesses it, one guess at a time, typed with `input()`.

- After each guess, print `Too large...` or `Too small...`.
- If the user types something that is not a whole number, print a warning and ask again. **Do not count it as a guess.**
- When the guess is correct, congratulate the user, print how many guesses they took, and end the program.

> **Fix-the-bugs version (likely):** You may get a broken version like the one below instead. It has the same kinds of bugs the original `Secret.py` had.
>
> ```python
> import random
> secret = random.randint(1, 100)
> turns = 0
> while True
>     guess = int(input("Your guess: ))
>     if guess > secret:
>         print("Too large...")
>         turns += 1
>     elif guess < secret:
>         print("Too small...")
>         turns += 1
>     else:
>         print(f"Congratulations, {turns} attempts")
> ```
>
> Bugs: (1) the colon is missing after `while True`; (2) the closing quote is missing in the `input` prompt; (3) the correct guess is never counted; (4) there is no `break`, so the loop never ends; (5) typing a non-number crashes the program with `ValueError`.

### Key concepts and common pitfalls

| Concept | Pitfall |
|---|---|
| `while True:` with `break` | Forgetting `break` gives an infinite loop. |
| `input()` always returns a `str` | Comparing `"50" > 42` raises a `TypeError`, so convert with `int()`. |
| `try` / `except ValueError` | Without it, typing `abc` crashes the program. Use `continue` to ask again. |
| Counter variable | Increase it **once per valid guess**, in one place. Increasing it only in the "too large/small" branches misses the winning guess. |
| `if` / `elif` / `else` | Using three separate `if`s works here, but `elif` shows the cases are mutually exclusive. |
| `random.randint(a, b)` | Both ends are **included**. (`random.randrange(1, 100)` would never pick 100.) |

### Sample answer

```python
#! /usr/bin/env python3
"""Guess a secret integer from 1 to 100; report the number of guesses."""

import random

LOW, HIGH = 1, 100


def main():
    secret = random.randint(LOW, HIGH)
    print(f"Guess the secret number between {LOW} and {HIGH}.")
    turns = 0
    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please enter a whole number.")
            continue                     # not counted as a guess
        turns += 1                       # every valid guess counts, including the winning one
        if guess > secret:
            print("Too large...")
        elif guess < secret:
            print("Too small...")
        else:
            print(f"Congratulations! You guessed it in {turns} attempt(s).")
            break


if __name__ == "__main__":
    main()
```

Sample run (with the secret = 18):

```
Guess the secret number between 1 and 100.
Your guess: 50
Too large...
Your guess: x
Please enter a whole number.
Your guess: 25
Too large...
Your guess: 12
Too small...
Your guess: 18
Congratulations! You guessed it in 4 attempt(s).
```

### Step-by-step explanation

1. **Pick the secret.** `random.randint(LOW, HIGH)` returns an integer from 1 to 100, with both ends included. The constants `LOW`/`HIGH` keep the range in one place.
2. **Start the counter.** Set `turns = 0` *before* the loop. If you set it inside the loop, it resets on every guess.
3. **Loop forever until a break.** We don't know in advance how many guesses the user needs, so `while True:` is the natural choice.
4. **Read and convert.** `int(input(...))` raises `ValueError` if the text is not a whole number. The `except` branch prints a warning and uses `continue` to jump back to the top of the loop. It skips `turns += 1`, so bad input is not counted.
5. **Count the guess.** We only reach `turns += 1` with a valid integer. It sits *before* the comparison, so the winning guess is counted too.
6. **Compare.** `if`/`elif`/`else` covers all three cases. The `else` branch is reached only when `guess == secret`.
7. **Stop.** Print the result, then `break` out of the loop. The program ends.

> **Related variant (`adder.py`):** Keep a running total of the numbers the user types, use `float()` instead of `int()`, and end on `q`/`Q`. Check `entry.lower() == "q"` **before** trying to convert.

---

## Problem 2 — Factorial and Fibonacci from Command-Line Arguments

### Problem statement

Write a program that takes **one or more** natural numbers as command-line arguments. For each argument `n`, print `n!` and the n-th Fibonacci number `F(n)`, where `F(0) = 0`, `F(1) = 1` and `F(n) = F(n-1) + F(n-2)`.

- Use **loops**, not recursion, for both functions.
- If an argument is not a natural number (for example `-3`, `abc` or `2.5`), print an error for that argument and **go on to the next one**.
- If no arguments are given, print a usage message.

```
$ python fib_fact.py 0 1 2 5 10 -3 abc
0: 0! = 1, F(0) = 0
1: 1! = 1, F(1) = 1
2: 2! = 2, F(2) = 1
5: 5! = 120, F(5) = 5
10: 10! = 3628800, F(10) = 55
-3: not a natural number
abc: not a natural number
```

### Key concepts and common pitfalls

| Concept | Pitfall |
|---|---|
| `sys.argv` is a list of **strings** | `argv[0]` is the script name. The real arguments are `argv[1:]`. Writing `for arg in argv[1]` loops over the *characters* of the first argument. This bug was in the original `factorial.py`. |
| Validation with `int()` | `int("-3")` works, so check `n < 0` yourself. Raising `ValueError` on purpose sends both kinds of bad input to the same `except` branch. |
| `continue` after an error | Without it, the code goes on and uses a bad or undefined `n`. This bug was also in the original. |
| Accumulator for factorial | Start at `result = 1`, not 0, because 0 times anything is 0. `range(2, n + 1)` includes `n`. For `n = 0` or `1` the loop runs zero times and the result is 1. |
| Fibonacci off-by-one | The original `fibo.py` returned `F(2) = 2`. Test against small values: F(0)=0, F(1)=1, F(2)=1, F(3)=2, F(5)=5, F(10)=55. |
| Tuple assignment `a, b = b, a + b` | Updating `a` and `b` on separate lines uses the *new* `a` to compute `b`, which is wrong. |
| Recursion versus iteration | Recursive Fibonacci is exponentially slow (`fibo_r(35)` takes seconds). The loop is O(n). |

### Sample answer

```python
#! /usr/bin/env python3
"""For every natural number on the command line, print n! and F(n)."""

from sys import argv


def factorial(n):
    """Iterative: 1 * 2 * 3 * ... * n  (0! = 1! = 1)."""
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result


def fibo(n):
    """Iterative: keep only the last two Fibonacci numbers."""
    current, nxt = 0, 1              # F(0), F(1)
    for _ in range(n):
        current, nxt = nxt, current + nxt
    return current


def main():
    if len(argv) < 2:
        print(f"usage: {argv[0]} N [N ...]")
        return
    for arg in argv[1:]:
        try:
            n = int(arg)
            if n < 0:
                raise ValueError
        except ValueError:
            print(f"{arg}: not a natural number")
            continue
        print(f"{n}: {n}! = {factorial(n)}, F({n}) = {fibo(n)}")


if __name__ == "__main__":
    main()
```

### Step-by-step explanation

1. **Check for arguments.** `len(argv) < 2` means only the script name is there, so print a usage message and stop.
2. **Loop over the real arguments.** `argv[1:]` skips the script name. Each `arg` is a string such as `"5"`.
3. **Validate.** `int(arg)` raises `ValueError` for `"abc"` or `"2.5"`. For `"-3"` it succeeds, so we `raise ValueError` ourselves. Both cases print an error and `continue` to the next argument.
4. **Factorial.** Start with `result = 1` and multiply by 2, 3, …, n. `range(2, n + 1)` stops *before* `n + 1`, so it includes `n`. For n = 0 or 1 the range is empty and 1 is returned, which is correct.
5. **Fibonacci.** `current` holds F(i) and `nxt` holds F(i+1). Each pass of the loop shifts the pair forward one step: `(F(i), F(i+1)) → (F(i+1), F(i) + F(i+1))`. After `n` passes, `current` is F(n). Trace for n = 3: `(0,1) → (1,1) → (1,2) → (2,3)`, which returns 2. ✔
6. **Print** with an f-string.

> **Also review:** the recursive versions (`factorial_r`, `fibo_r`), whose base case is `n < 2`; `is_prime` (try divisors up to `int(n**0.5) + 1`); `sum_digits` (`n % 10` gives the last digit, `n //= 10` removes it); and `factor` (a nested `while` divides out each factor).

---

## Problem 3 — Longest Lines in a Text File

### Problem statement

Write a program that takes a file name as a command-line argument and prints:

1. the length of the longest line in the file, and
2. **every** line that has that length (there may be ties), in the order they appear.

Line lengths must **not** include the newline character. If no file name is given, or the file cannot be opened, print an error message.

```
$ cat t.txt
ab
hello
world
hi
$ python longest.py t.txt
5
hello
world
```

### Key concepts and common pitfalls

| Concept | Pitfall |
|---|---|
| `with open(path, encoding="utf-8") as f:` | Forgetting `with` (or `close()`) leaves the file open. Leaving out `encoding` can break on Windows with non-ASCII text. |
| Looping over a file gives one line at a time | Every line except perhaps the last ends in `"\n"`. Without `rstrip("\n")` every length is off by one. |
| "Best so far" pattern | Start `max_len = 0`. The original lecture code started at `1`, which is wrong for a file with only empty lines. |
| Handling ties | When a line is longer, **replace** the list (`longest = [line]`). When it is equally long, **append**. Using `>=` for both, or only keeping a single line, loses the ties. |
| `if` / `elif` | The original had the typo `olif`. Watch your spelling and indentation. |
| Error handling | `open()` on a missing file raises `FileNotFoundError` (a subclass of `OSError`). |
| `strip()` versus `rstrip("\n")` | `strip()` also removes leading and trailing spaces, which changes the length. Use `rstrip("\n")` if spaces count. |

### Sample answer

```python
#! /usr/bin/env python3
"""Print the length of the longest line(s) in a file, then the line(s)."""

from sys import argv, exit


def longest_lines(lines):
    """Return (max_length, list_of_lines_having_that_length)."""
    max_len = 0
    longest = []
    for line in lines:
        line = line.rstrip("\n")
        if len(line) > max_len:          # new record: start a new list
            max_len = len(line)
            longest = [line]
        elif len(line) == max_len:       # tie: add to the list
            longest.append(line)
    return max_len, longest


def main():
    if len(argv) < 2:
        exit(f"usage: {argv[0]} FILE")
    try:
        with open(argv[1], encoding="utf-8") as f:
            max_len, longest = longest_lines(f)
    except OSError as e:
        exit(f"{argv[0]}: cannot read {argv[1]}: {e.strerror}")
    print(max_len)
    for line in longest:
        print(line)


if __name__ == "__main__":
    main()
```

### Step-by-step explanation

1. **Check the argument.** With no file name, `exit()` prints the usage message and stops.
2. **Open the file safely.** `with open(...)` closes the file automatically, even if an error happens. The `try`/`except OSError` turns "file not found" or "permission denied" into a clean message instead of a traceback.
3. **Pass the file object straight to the function.** A file object can be looped over line by line, so `longest_lines` works with any iterable of strings. You can test it with a plain list: `longest_lines(["ab", "hello", "world"])` returns `(5, ["hello", "world"])`.
4. **Strip the newline.** `line.rstrip("\n")` removes only the line ending, so spaces inside the line still count.
5. **Track the best so far.**
   - Longer than the current maximum: update `max_len` and **replace** the list with a list holding just this line.
   - Equal to the current maximum: **append** it, because it is a tie.
   - Shorter: do nothing.
6. **Print** the maximum, then each longest line in file order.

> **Related variants in the same style:**
> - `palindromes.py`: `w == w[::-1]`, after `strip().lower()` and an `isalpha()` filter.
> - `mirrorwords.py`: put the words in a **set** for fast `in` lookups. The test `w < w[::-1]` lists each pair once and skips palindromes.
> - `count_chars.py`: `counts[c] = counts.get(c, 0) + 1`, or use `collections.Counter`.
> - `missing_numbers.py`: `set(range(min, max + 1)) - set(numbers)`.

---

## Last-minute checklist

- [ ] `argv[1:]` for the arguments, not `argv[1]`. Arguments are **strings**, so convert them.
- [ ] `int()`/`float()` inside `try`/`except ValueError`, followed by `continue`.
- [ ] Accumulators start at the right value: sum → `0`, product → `1`, max length → `0`.
- [ ] `range(a, b)` **does not include** `b`.
- [ ] Every `while True:` has a reachable `break`.
- [ ] Use tuple assignment for "update two variables at once" (`a, b = b, a + b`).
- [ ] Open files with `with open(path, encoding="utf-8") as f:` and `rstrip("\n")` each line.
- [ ] String tools: `.strip()`, `.lower()`, `.isalpha()`, `.isdigit()`, `.split()`, `[::-1]`.
- [ ] Every `if`/`elif`/`while`/`for`/`def` line ends in a colon, every quote is closed, and the indentation is consistent.
- [ ] Test small edge cases by hand: 0, 1, a negative number, an empty file, a tie.
