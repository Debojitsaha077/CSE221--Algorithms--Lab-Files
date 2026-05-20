import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    m = int(input_data[1])
    degrees = [0]* (n + 1)

    total_endpoints = 2 * m
    for i in range(2, 2 + total_endpoints):
        node = int(input_data[i])
        degrees[node] += 1

    odd_count = 0
    for i in range(1, n + 1):
        if degrees[i] % 2 != 0:
            odd_count += 1

    if odd_count == 0 or odd_count == 2:
        print("YES")
    else:
        print("NO")

if __name__ == '__main__':
    solve()