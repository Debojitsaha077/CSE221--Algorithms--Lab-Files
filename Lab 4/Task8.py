import sys
import math

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    q = int(input_data[1])
    adj = [[] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if i != j and math.gcd(i, j) == 1:
                adj[i].append(j)

    results = []
    idx = 2
    for _ in range(q):
        x = int(input_data[idx])
        k = int(input_data[idx + 1])
        idx += 2

        if k <= len(adj[x]):
            results.append(str(adj[x][k - 1]))
        else:
            results.append("-1")
            
    sys.stdout.write("\n".join(results) + "\n")

if __name__ == '__main__':
    solve()