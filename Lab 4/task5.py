import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    m = int(input_data[1])
    scores = [0]* (n + 1)
    u_start = 2
    
    for i in range(m):
        u = int(input_data[u_start + i])
        scores[u] -= 1

    v_start = 2 + m
    for i in range(m):
        v = int(input_data[v_start + i])
        scores[v] += 1 

    result = [str(scores[i]) for i in range(1, n + 1)]
    sys.stdout.write(" ".join(result) + "\n")

if __name__ == '__main__':
    solve()