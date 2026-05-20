import sys
input = sys.stdin.readline
write = sys.stdout.write

def multiply_matrices(A, B, mod):
    return [
        [(A[0][0]*B[0][0] + A[0][1]*B[1][0]) % mod, (A[0][0]*B[0][1] + A[0][1]*B[1][1]) % mod],
        [(A[1][0]*B[0][0] + A[1][1]*B[1][0]) % mod, (A[1][0]*B[0][1] + A[1][1]*B[1][1]) % mod]
    ]

def fast_matrix_power(A, X, mod):
    result = [
        [1, 0],
        [0, 1]
    ]
    base = A
    
    while X > 0:
        if X % 2 == 1:
            result = multiply_matrices(result, base, mod)
        base = multiply_matrices(base, base, mod)
        X //= 2
        
    return result

def solve():
    t_str = input().strip()
    if not t_str:
        return
        
    T = int(t_str)
    
    for _ in range(T):
        line = input().strip()
        if not line:
            continue
            
        a, n, m = map(int, line.split())

        A = [
            [a % m, 1],
            [0, 1]
        ]

        res = fast_matrix_power(A, n, m)
        ans = (res[0][1] * (a % m)) % m
        write(str(ans) + "\n")

if __name__ == '__main__':
    solve()