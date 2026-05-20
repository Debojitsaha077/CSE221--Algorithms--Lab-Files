import sys
from bisect import bisect_left, bisect_right

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    q = int(input_data[1])

    a = [int(x) for x in input_data[2 : n + 2]]

    out = []
    idx = n + 2
    for _ in range(q):
        x = int(input_data[idx])
        y = int(input_data[idx + 1])
        idx += 2

        left_bound = bisect_left(a, x)
        right_bound = bisect_right(a, y)

        out.append(str(right_bound - left_bound))

    print('\n'.join(out))

if __name__ == '__main__':
    solve()