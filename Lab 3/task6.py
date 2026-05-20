import sys
input = sys.stdin.readline
write = sys.stdout.write

def solve():

    n_str = input().strip()
    if not n_str:
        return
    n = int(n_str)

    line = input().strip()
    if not line:
        return
    A = list(map(int, line.split()))
    
    result = []
    def build_order(left, right):
        if left > right:
            return

        mid = (left + right) // 2
        result.append(str(A[mid]))

        build_order(left, mid - 1)
        build_order(mid + 1, right)

    build_order(0, n - 1)
    write(" ".join(result) + "\n")

if __name__ == '__main__':
    solve()