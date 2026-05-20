import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    N = int(input_data[0])
    A = [int(x) for x in input_data[1 : N + 1]]

    M = int(input_data[N + 1])
    B = [int(x) for x in input_data[N + 2 : N + 2 + M]]

    p1 = 0
    p2 = 0
    result = []

    while p1 < N and p2 < M:
        if A[p1] <= B[p2]:
            result.append(A[p1])
            p1 += 1
        else:
            result.append(B[p2])
            p2 += 1

    while p1 < N:
        result.append(A[p1])
        p1 += 1

    while p2 < M:
        result.append(B[p2])
        p2 += 1

    print(' '.join(map(str, result)))

if __name__ == '__main__':
    solve()