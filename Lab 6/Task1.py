import sys
from collections import deque

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    iterator = iter(input_data)
    try:
        T = int(next(iterator))
    except StopIteration:
        return
        
    out = []
    for _ in range(T):
        N = int(next(iterator))
        M = int(next(iterator))
        
        adj = [[] for _ in range(N + 1)]
        in_degree = [0]* (N + 1)
        for _ in range(M):
            u = int(next(iterator))
            v = int(next(iterator))
            adj[u].append(v)
            in_degree[v] += 1

        queue = deque()
        for i in range(1, N + 1):
            if in_degree[i] == 0:
                queue.append(i)
                
        topo_order = []
        while queue:
            u = queue.popleft()
            topo_order.append(u)
            
            for v in adj[u]:
                in_degree[v] -= 1
                if in_degree[v] == 0:
                    queue.append(v)
        if len(topo_order) == N:
            out.append(" ".join(map(str, topo_order)) + "\n")
        else:
            out.append("-1\n")

    sys.stdout.write("".join(out))

if __name__ == '__main__':
    solve()