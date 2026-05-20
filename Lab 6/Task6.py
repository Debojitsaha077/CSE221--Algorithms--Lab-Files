import sys
from collections import deque

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    it = iter(input_data)
    out = []

    while True:
        try:
            S_str = next(it)
            C_str = next(it)
        except StopIteration:
            break
            
        S = int(S_str)
        C = int(C_str)
        n = int(next(it))

        dist = [-1] * 10000
        for _ in range(n):
            forbidden = int(next(it))
            dist[forbidden] = -2

        if S == C:
            out.append("0\n")
            continue

        q = deque([S])
        dist[S] = 0
        while q:
            u = q.popleft()

            if u == C:
                break
            curr_d = dist[u]

            for p in (1, 10, 100, 1000):
                d = (u // p) % 10
                nxt_up = u + p if d < 9 else u - 9 * p
                if dist[nxt_up] == -1:
                    dist[nxt_up] = curr_d + 1
                    q.append(nxt_up)

                nxt_down = u - p if d > 0 else u + 9 * p
                if dist[nxt_down] == -1:
                    dist[nxt_down] = curr_d + 1
                    q.append(nxt_down)

        if dist[C] >= 0:
            out.append(str(dist[C]) + "\n")
        else:
            out.append("-1\n")
    sys.stdout.write("".join(out))

if __name__ == '__main__':
    solve()