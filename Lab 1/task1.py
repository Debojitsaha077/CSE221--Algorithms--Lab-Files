t = int(input())

for _ in range(t):
    n = int(input())
    
    if n & 1:
        print(f"{n} is an Odd number.")
    else:
        print(f"{n} is an Even number.")