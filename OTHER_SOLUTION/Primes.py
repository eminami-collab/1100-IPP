"""
Determine whether a given positive intiger is prime or not.
"""
from sys import argv, exit

def is_prime(number):
    if number == 1:
        return False
    for divisor in range(2, int(number**0.5) + 1):
        if number % divisor == 0:
            return False
    return True

try:
    number = int(argv[1])
    if number < 1:
        raise ValueError
except (IndexError, ValueError):
    exit(f"{argv[0]}: Incorrect argument.")
    
print(f"{number}: is {'not ' if not is_prime(number) else ''}prime")




