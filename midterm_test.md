# 1100-IPP/2026Z — Midterm Test Summary

**Date:** December 4, 2026
**Source:** `pdfs/midterm exam ipp2026.pdf`

## General Rules

- Each solution is a **Python file** run from the command line that produces the described result for the expected input.
- Name files **exactly** as given in each problem.
- Put a **comment line with your name** near the top of each file.
- Work on your own. The official Python documentation and class notes are allowed.
  - Google search results are often poor or wrong.
  - **Do not** share solutions or use AI chatbots.
- Submit all solutions by **email** as separate attachments in a single message to `Robert.Budzynski@fuw.edu.pl`.

---

## Problem 1 — `nth_prime.py`

**Task:** Find and print the **n-th prime number**, where 2 is the 1st, 3 the 2nd, 5 the 3rd, and so on.

- **Input:** `n` as a command-line argument.
- **Requirement:** The program should be **efficient**.
- **Example:**
  ```
  $ ./nth_prime.py 10000
  104729
  ```

**Key ideas:** Use `sys.argv`. A Sieve of Eratosthenes works well. Estimate an upper bound with `n(ln n + ln ln n)` for n ≥ 6.

---

## Problem 2 — `approxsin.py`

**Task:** Approximate `sin(x)` with its Taylor series around zero:

$$\sin(x) = \sum_{n=0}^{\infty} \frac{(-1)^n}{(2n+1)!}\, x^{2n+1}$$

- **Input:** Two floating-point arguments, `x` and `ε` (precision).
- **Stopping rule:** Add terms until the **absolute value of the last term added** is within `ε`.
- **Output:** The approximate value of `sin(x)` and the **number of terms** used.
- **Requirement:** Use the periodicity and symmetry of sine to **reduce `x` to the interval [0, π/2]** before summing the series, since the series is slow for large |x|.

**Key ideas:** Reduce `x` modulo 2π, then use `sin(-x) = -sin(x)` and `sin(π - x) = sin(x)` to reach [0, π/2], keeping track of the sign. Compute each term from the previous one: `term *= -x² / ((2n+2)(2n+3))`.

---

## Problem 3 — `active.py`

**Task:** Use the log file `logs.txt` to find the website's **most active users**.

- Each line of `logs.txt` is one page load and holds:
  - the **date and time**,
  - a **user ID** (number),
  - a **page ID** (number).
- **Active user** means both of these are true:
  1. The user visited on **at least two different dates**.
  2. The user visited **at least three different pages** (on any dates).
- **Output:** One line per active user with the **user ID** and their **total number of page visits**, **sorted by visit count from highest to lowest**.

**Key ideas:** For each user, keep a set of dates, a set of pages and a visit counter (for example with dicts or `collections.defaultdict`). Filter with `len(dates) >= 2 and len(pages) >= 3`, then sort by count in descending order.

---

## Checklist

| File            | Input                        | Output                               |
|-----------------|------------------------------|--------------------------------------|
| `nth_prime.py`  | `n` (CLI argument)           | n-th prime                           |
| `approxsin.py`  | `x`, `ε` (CLI arguments)     | approximate sin(x) and number of terms |
| `active.py`     | `logs.txt`                   | user ID and visit count, sorted descending |
