from sys import argv, exit

if len(argv) < 2:
    exit(f"{argv[0]}: Provide at least one argument - a number")

#number = int(argv[1])
for arg in argv[1:]:
    number = int(arg)
    if number < 0:
        print(f"{arg}: Is not a positive intiger")
        continue
    result = 0
    while number:
        result += number % 10
        number //= 10
    print(result)
