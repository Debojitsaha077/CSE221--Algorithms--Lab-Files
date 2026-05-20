import sys

def solve():
    input_data = sys.stdin.read().split()
    
    if not input_data:
        return

    iterator = iter(input_data)
    
    try:
        n = int(next(iterator))
        a = []
        for _ in range(n):
            a.append(int(next(iterator)))
    except StopIteration:
        return

    ops = []
    
    for _ in range(n):
        
        for j in range(n - 2):
            if a[j] > a[j+2]:
                temp = a[j]
                a[j] = a[j+2]
                a[j+2] = temp

                ops.append(f"{j + 1} {j + 3}")

    possible = True
    for i in range(n - 1):
        if a[i] > a[i+1]:
            possible = False
            break
            
    if possible:
        print("YES")
        print(len(ops))

        sys.stdout.write('\n'.join(ops))
        if ops:
            print()
    else:
        print("NO")

if __name__ == '__main__':
    solve()