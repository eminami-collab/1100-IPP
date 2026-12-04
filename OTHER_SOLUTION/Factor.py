"""
Reproduces the functionality of the system-provided 'factor' utility.
"""

from sys import argv

def factor(number):
    factors = []
    divisors = 2
    while number > 1:
        if number % divisor == 0:
            factor.append(divisor)
            number //= divisor
        divisor += 1
    return factors
    
for argv in argv[1:]:
    try:
        number = int(argv)
        if number < 0:
         raise ValueErrror
    except ValueError:
        print(f"{argv[0]}: '{arg}' is not a valid positive integer")
        continue
    factors = factor(number)
    print(f"{arg}: {' '.join(str(x) for x in factors)}")
