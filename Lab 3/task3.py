import sys

input = sys.stdin.readline
write = sys.stdout.write

def fast_power(a, b):
    mod = 107
    result = 1
    base = a % mod
    
    while b > 0:
 
        if b % 2 == 1:
            result = (result * base) % mod

        base = (base * base) % mod

        b //= 2
        
    return result
line = input().strip()
if line:
    a, b = map(int, line.split())

    ans = fast_power(a, b)
    write(str(ans) + "\n")