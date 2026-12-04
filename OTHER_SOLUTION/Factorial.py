from sys import argv

def factorial(number):
    if number in (0,1):
        return 1
    return number * factorial(number - 1)

for arg in argv[1]:
    try:
        number = int(arg)
        if number < 0:
            raise ValueError
    except ValueError:
        print(f"{arg}: Not a valid natural number")
    print(f"{arg}: {factorial(number):}")
