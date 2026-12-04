from sys import argv

def fibo_r(n):
    if n in (0, 1):
        return n
    return fibo_r(n-1) + fibo_r(n-2)

def fibo_i(n):
    if n == 0:
        return 0    
    f, ff = 1, 0
    for _ in range(n):
        f, ff = f + ff, f
    return f
    
n = int(argv[1])
print(f"{n = }; {fibo_r(n) = }")
