import sys

if len(sys.argv) < 2:
    print("Mistake: Give age as an argument in the terminal!")
    sys.exit()

age = float(sys.argv[1])

if age < 0:
    print("Incorrect age")
elif age <= 1:
    print("Baby")
elif age < 18:
    print("Child")
elif age < 120:
    print("Adult")
else:
    print("People dont live that long")
