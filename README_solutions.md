# IPP2026 — Python Solutions Study Guide

All refactored solutions live in [`solutions/`](solutions/). Each one:

- starts with a docstring describing the problem,
- puts the logic in small functions, so you can `import` and test them,
- runs through `main()` behind `if __name__ == "__main__":`,
- checks its input and prints a clear error instead of crashing with a traceback.

The original files were **not deleted**. They are still in the root, `lecture05/`, `lecture06/` and `lecture0600/` for reference.

## What was merged

| Solution | Merged from | Main fixes |
|---|---|---|
| `adder.py` | `Adder.py` | `q` now works as well as `Q`; prompts translated to English; typos fixed; `sum` (which shadowed a built-in) renamed to `total` |
| `secret.py` | `Secret.py`, `lecture05/adder.py` (actually the guessing game, saved under the wrong name), `quiz.py` | syntax errors fixed (missing `:` and `"`); the correct guess is now counted; random secret (taken from `quiz.py`); non-number input no longer crashes |
| `age.py` | `Age.py` | also rejects input that is not a number |
| `sum_digits.py` | `List.py`, `Sumdigits.py` (same problem, different names) | combined `isdigit()` validation with arithmetic digit summing |
| `count_chars.py` | `Count_chars.py`, `lecture06/`, `lecture0600/count_chars.py` | missing `:` and import fixed; misplaced `return` fixed; file path passed as an argument; UTF-8 encoding |
| `factor.py` | `Factor.py`, `lecture05/factor.py` (stub) | the half-finished version had many typos (`divisors`/`divisor`, `factor.append`, `ValueErrror`, `arg`, loop variable shadowing `argv`); now uses the faster √n algorithm |
| `factorial.py` | `Factorial.py`, `lecture06/`, `lecture0600/factorial.py` | `argv[1]` → `argv[1:]` (it was looping over the characters of the first argument); missing `continue` after an error |
| `fibo.py` | `Fibo.py`, `lecture06/`, `lecture0600/fibo.py`, `lecture06/3q` & `lecture0600/3q` (copies of fibo) | **off-by-one bug** in the root version (`fibo_i(2)` returned 2, should be 1); the lecture version was correct but needed a special case for 0. Now one simpler, correct loop |
| `primes.py` | `Primes.py`, `lecture05/primes.py` | `is_prime` uses `< 2` to cover every edge case; typos fixed |
| `longest.py` | `Longest.py`, `lecture06/`, `lecture0600/longest.py` | the lecture versions had `olif`, `maxl = 1` and a broken indent; the root version was unfinished (`cdn (dokończ!)`). Completed |
| `palindromes.py` | `Palindromes.py`, `lecture06/` & `lecture0600/palindoromes.py` (misspelled name) | `palindormes` typo fixed; the "letters only" rule (`isalpha()`) was missing and is now enforced |
| `mirrorwords.py` | `lecture06/`, `lecture0600/mirrorwords.py` (both were only stubs) | fully implemented |
| `mkwordlist.py` | `lecture06/mkwordlist.py` | output file can be passed as an argument; UTF-8 encoding |
| `missing_numbers.py` | `lecture06/number_.py` | had a syntax error and was unfinished. Completed; the stray mirror-words docstring removed |

`lecture05/test.py` (`print(5)`) was not carried over.

Test data: `lecture06/DATA/Ulysses.txt` and `lecture06/DATA/numbers.txt`.

---

## 1. `adder.py` — Running sum

**Goal:** Read numbers typed by the user. After each one, print the running total. Warn on input that is not a number. Quit on `Q`/`q`.

```python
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
```

**How it works**
1. `total` starts at `0.0`.
2. `while True` repeats until we `break`.
3. `.strip()` removes extra spaces. `.lower() == "q"` accepts both `Q` and `q`.
4. `float(entry)` raises `ValueError` for input that is not a number. We catch it, print a warning and `continue` (skip the print).
5. Otherwise we add the number to the total and print it.

**Improvements:** the original only accepted uppercase `Q` and used the name `sum`, which hides Python's built-in `sum()`.

---

## 2. `secret.py` — Guess the secret number

**Goal:** The user guesses an integer from 1 to 100. After each guess, say "too large" or "too small". When the guess is right, congratulate the user and report how many guesses it took.

```python
import random

LOW, HIGH = 1, 100

def main():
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
```

**How it works**
1. `random.randint(1, 100)` picks the secret (both ends included).
2. Each loop reads one guess. Invalid input is rejected and not counted.
3. `turns += 1` runs **before** the comparison, so the winning guess counts too.
4. `if/elif/else` gives the hint, or congratulates and ends the loop.

**Improvements:** `Secret.py` never counted the winning guess, so it reported one guess too few. `lecture05/adder.py` would not run because of syntax errors. The hard-coded `42` is replaced by a random number, which is what `quiz.py` was starting to do.

---

## 3. `age.py` — Age classifier

**Goal:** Classify an age given on the command line.

```python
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
```

**How it works**
1. `argv[1]` is the first argument. If it is missing we get `IndexError`; if it is not a number we get `ValueError`.
2. `exit("message")` prints the message to stderr and ends the program with an error code.
3. `classify` checks the ranges in increasing order. Each `return` exits the function, so we don't need `elif`.

---

## 4. `sum_digits.py` — Sum of digits

**Goal:** For each command-line argument, print the sum of its decimal digits.

```python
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
```

**How it works**
1. `arg.isdigit()` is true only for strings made of digits, so it rejects `-5`, `3.2` and `abc` without a `try`.
2. `number % 10` gives the last digit. `number //= 10` removes it. The loop stops when the number reaches 0.
3. Example: 123 → 3 + 2 + 1 = 6.

**Improvements:** `Sumdigits.py` crashed on input that is not a number (`int("abc")`). `List.py` did the same job in a different way. This version combines the safe check from one with the arithmetic from the other. A one-line alternative is `sum(int(d) for d in arg)`.

---

## 5. `count_chars.py` — Character frequencies

**Goal:** Count how often each character appears in a text file, ignoring case.

```python
from collections import Counter

def count_chars(text):
    return Counter(text)

def count_chars_manual(text):
    counters = {}
    for char in text:
        counters[char] = counters.get(char, 0) + 1
    return counters

def main():
    try:
        path = argv[1]
        top = int(argv[2]) if len(argv) > 2 else None
    except (IndexError, ValueError):
        exit(f"usage: {argv[0]} FILE [N]")
    with open(path, encoding="utf-8") as f:
        text = f.read().lower()
    for char, count in count_chars(text).most_common(top):
        print(f"{char!r}: {count}")
```

**How it works**
1. `count_chars_manual` shows the classic dictionary pattern: `dict.get(key, 0)` returns 0 for a key we haven't seen yet.
2. `Counter` does the same in one call and adds `.most_common(n)`, which returns `(char, count)` pairs sorted by count. `n=None` returns all of them.
3. `.lower()` merges `A` and `a`.
4. `{char!r}` prints the `repr`, so you can see characters like `' '` and `'\n'`.
5. `with open(...)` closes the file automatically.

**Improvements:** the lecture versions had a `return` inside the loop (so they counted only one character), a missing `:`, a missing `import Counter`, and a hard-coded path.

Example: `python count_chars.py lecture06/DATA/Ulysses.txt 5`

---

## 6. `factor.py` — Prime factorisation

**Goal:** Reproduce the Unix `factor` command, for example `360: 2 2 2 3 3 5`.

```python
def factor(number):
    factors = []
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            factors.append(divisor)
            number //= divisor
        divisor += 1
    if number > 1:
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
```

**How it works**
1. Try divisors from 2 upward. The inner `while` divides out each factor as many times as it goes in (360 → 2, 2, 2 …).
2. Because small factors are removed first, every divisor that is found must be prime.
3. We only need to test up to √number. Whatever is left after that and is > 1 is itself a prime factor (for example 97).
4. `raise ValueError` for negative numbers reuses the same `except` branch.
5. `print(..., *list)` unpacks the list, so its items are printed separated by spaces.

**Improvements:** fixed 6 bugs (`divisors` vs `divisor`, `factor.append` vs `factors.append`, `ValueErrror`, an undefined `arg`, a `for argv in argv` that overwrote `argv`, wrong indentation). Stopping at √n makes it much faster for large primes.

---

## 7. `factorial.py` — Factorial

**Goal:** Print `n!` for each natural number given on the command line.

```python
def factorial_r(number):
    if number < 2:
        return 1
    return number * factorial_r(number - 1)

def factorial_i(number):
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
```

**How it works**
1. **Recursive:** `n! = n · (n−1)!`. The base case `n < 2` returns 1 (0! = 1! = 1).
2. **Iterative:** multiply 2·3·…·n. For n = 0 or 1 the loop doesn't run, so the result stays 1. No special case is needed.
3. The iterative version is used because recursion hits Python's depth limit (about 1000).

**Improvements:** `Factorial.py` looped over `argv[1]`, which is the characters of the first argument, instead of `argv[1:]`. All versions were missing `continue` after an error, so they then used an undefined or old `number`.

---

## 8. `fibo.py` — Fibonacci numbers

**Goal:** Print F(n), where F(0)=0, F(1)=1 and F(n)=F(n−1)+F(n−2).

```python
def fibo_r(n):
    if n < 2:
        return n
    return fibo_r(n - 1) + fibo_r(n - 2)

def fibo_i(n):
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
```

**How it works**
1. **Recursive:** a direct translation of the definition. It is very slow (about 2ⁿ calls) because it computes the same values over and over.
2. **Iterative:** keep only the last two values. Starting from `(0, 1)`, each step shifts the pair forward: (0,1) → (1,0) → (1,1) → (2,1) → (3,2)…, so after `n` steps `current` = F(n).
3. Tuple assignment `a, b = b_expr, a_expr` evaluates the right side first, so no temporary variable is needed.
4. `f"{n = }"` is the self-documenting f-string (Python 3.8+). It prints `n = 10`.

**Improvements:** the root `Fibo.py` had an **off-by-one bug**: it looped `n` times starting from `(1, 0)`, so `fibo_i(2)` returned 2. The lecture version was correct but needed an `if n == 0` special case. Starting from `(0, 1)` and looping exactly `n` times is correct with no special case. A test checks that `fibo_r(i) == fibo_i(i)` for i < 20.

---

## 9. `primes.py` — Primality test

**Goal:** Say whether a positive integer is prime.

```python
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
```

**How it works**
1. Numbers below 2 are not prime.
2. If `n = a·b`, one of the two factors is ≤ √n, so testing divisors up to `int(√n)` is enough.
3. The first divisor found means "not prime". If none is found, the number is prime.
4. The conditional expression inside the f-string inserts `"not "` only when needed.

**Improvements:** `number < 2` is safer than `number == 1`, because the function also works correctly for 0 and negative numbers when imported.

---

## 10. `longest.py` — Longest lines in a file

**Goal:** Print the length of the longest line(s) in a file, then the lines themselves.

```python
def longest_lines(lines):
    maxl = 0
    longest = []
    for line in lines:
        line = line.rstrip("\n")
        length = len(line)
        if length > maxl:
            maxl = length
            longest = [line]
        elif length == maxl:
            longest.append(line)
    return maxl, longest
```

**How it works**
1. Go through the file once, keeping the best length so far (`maxl`) and every line with that length.
2. A **longer** line resets the list. A line of **equal** length is added to it, so ties are kept.
3. `rstrip("\n")` removes only the newline, so it isn't counted in the length.
4. The function takes any iterable, either an open file or a list, which makes it easy to test.

**Improvements:** the lecture versions had `olif`, `maxl = 1` (the digit one instead of the letter `l`) and appended every line. The root version was unfinished.

---

## 11. `palindromes.py` — Long palindromes

**Goal:** In a word list (one word per line), find palindromes of length 7 or more, made only of letters, ignoring case.

```python
MINL = 7

def is_palindrome(word):
    return word == word[::-1]

def main():
    if len(argv) < 2:
        exit(f"usage: {argv[0]} WORDFILE")
    with open(argv[1], encoding="utf-8") as f:
        words = (line.strip().lower() for line in f)
        for w in words:
            if len(w) >= MINL and w.isalpha() and is_palindrome(w):
                print(w)
```

**How it works**
1. `word[::-1]` reverses a string by slicing with step −1.
2. The generator expression `( ... for line in f)` handles one line at a time, so even a huge file uses little memory.
3. `.lower()` makes the check ignore case (`Racecar` → `racecar`).
4. The checks are ordered so the cheap length test runs first.

**Improvements:** fixed the `palindormes` typo, which raised a `NameError`. Added the missing letters-only rule (`isalpha()`).

---

## 12. `mirrorwords.py` — Mirror-word pairs

**Goal:** Find pairs like `stressed`/`desserts`, where one word is the other reversed. Exclude palindromes, words with characters other than letters, and words shorter than a minimum length. Ignore case, and print each pair once.

```python
MINL = 4

def mirror_pairs(words, minl=MINL):
    wordset = {w.lower() for w in words if len(w) >= minl and w.isalpha()}
    pairs = []
    for w in wordset:
        r = w[::-1]
        if w < r and r in wordset:
            pairs.append((w, r))
    return sorted(pairs)
```

**How it works**
1. Build a **set** of lowercase, letters-only words. Membership tests (`r in wordset`) on a set take constant time on average, so the whole search is O(n), not O(n²).
2. For each word, reverse it and check whether the reverse is also in the set.
3. The single condition `w < r` does two jobs:
   - a palindrome has `w == r`, so it is skipped;
   - each pair passes only once, from its alphabetically smaller word.
4. The pairs are sorted so the output is predictable.

---

## 13. `mkwordlist.py` — Unique word list

**Goal:** Extract the unique words (letters only, lowercase, punctuation removed) from a text and save them sorted, one per line.

```python
from string import punctuation

def extract_words(text):
    chunks = (s.strip(punctuation) for s in text.split())
    return {w.lower() for w in chunks if w.isalpha()}

def main():
    if len(argv) < 2:
        exit(f"usage: {argv[0]} TEXTFILE [OUTFILE]")
    outfile = argv[2] if len(argv) > 2 else "wordlist.txt"
    with open(argv[1], encoding="utf-8") as f:
        words = extract_words(f.read())
    print(len(words))
    with open(outfile, "w", encoding="utf-8") as f:
        for w in sorted(words):
            print(w, file=f)
```

**How it works**
1. `text.split()` with no argument splits on any whitespace.
2. `.strip(punctuation)` removes punctuation from both ends (`"word,"` → `"word"`).
3. `isalpha()` drops anything left that contains digits, hyphens or apostrophes. An empty string is also rejected, because `"".isalpha()` is `False`.
4. A set comprehension removes duplicates. `sorted()` puts them in alphabetical order.
5. `print(w, file=f)` writes a line to the file and adds the newline for you.

Ulysses.txt gives 28,651 unique words.

---

## 14. `missing_numbers.py` — Missing integers

**Goal:** Given a file of integers, one per line, print every integer between the smallest and the largest that does not appear in the file.

```python
def missing(numbers):
    numbers = set(numbers)
    if not numbers:
        return []
    return sorted(set(range(min(numbers), max(numbers) + 1)) - numbers)

def main():
    if len(argv) < 2:
        exit(f"usage: {argv[0]} FILE")
    with open(argv[1], encoding="utf-8") as f:
        numbers = [int(line) for line in f if line.strip()]
    for n in missing(numbers):
        print(n)
```

**How it works**
1. Read the integers. `int()` ignores surrounding whitespace and newlines. Blank lines are skipped.
2. `range(min, max + 1)` is every integer that should be there. `+ 1` is needed because `range` excludes its end.
3. **Set difference** `full - present` gives exactly the missing numbers.
4. An empty file returns `[]` instead of crashing in `min()`.

**Improvements:** the original had a syntax error (`int.strip()`), assigned to `min` and `max` (hiding the built-ins), and was unfinished.

---

## Quick reference: patterns used throughout

| Pattern | Example |
|---|---|
| Command-line arguments | `from sys import argv` · `argv[0]` = script name, `argv[1:]` = arguments |
| Exit with an error | `exit("message")` from `sys` |
| Validate in one `except` | `if n < 0: raise ValueError` inside the `try` |
| Safe file handling | `with open(path, encoding="utf-8") as f:` |
| Reverse a string | `s[::-1]` |
| Counting | `collections.Counter(...).most_common(n)` |
| Remove duplicates / fast lookup | `set`, `{... for ...}` |
| Swap or shift without a temporary variable | `a, b = a + b, a` |
| Script / module guard | `if __name__ == "__main__": main()` |
