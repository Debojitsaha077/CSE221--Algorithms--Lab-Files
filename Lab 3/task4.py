import sys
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

    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    T = int(input_data[0])
    idx = 1
    
    out = []
    mod = 10**9 + 7

    for _ in range(T):
        a11 = int(input_data[idx])
        a12 = int(input_data[idx+1])
        a21 = int(input_data[idx+2])
        a22 = int(input_data[idx+3])
        X = int(input_data[idx+4])
        idx += 5

        A = [
            [a11 % mod, a12 % mod],
            [a21 % mod, a22 % mod]
        ]

        res = fast_matrix_power(A, X, mod)
        out.append(f"{res[0][0]} {res[0][1]}\n{res[1][0]} {res[1][1]}\n")

    sys.stdout.write("".join(out))

if __name__ == '__main__':
    solve()