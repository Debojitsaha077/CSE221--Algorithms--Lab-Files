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
            n_str = next(it)
        except StopIteration:
            break

        n = int(n_str)
        A = next(it)
        B = next(it)
        adj = [[False] * 26 for _ in range(26)]

        for _ in range(n):
            w = next(it)
            u = ord(w[0]) - 65
            v = ord(w[-1]) - 65
            adj[u][v] = True

        if A == B:
            out.append("YES\n")
            continue
        start_node = ord(A[-1]) - 65
        target_node = ord(B[0]) - 65

        q = deque([start_node])
        visited = [False] * 26
        visited[start_node] = True
        found = False
        while q:
            curr = q.popleft()
            if curr == target_node:
                found = True
                break

            for nxt in range(26):
                if adj[curr][nxt] and not visited[nxt]:
                    visited[nxt] = True
                    q.append(nxt)
        if found:
            out.append("YES\n")
        else:
            out.append("NO\n")

    sys.stdout.write("".join(out))

if __name__ == '__main__':
    solve()