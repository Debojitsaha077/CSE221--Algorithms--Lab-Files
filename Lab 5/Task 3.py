import sys
from collections import deque

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    m = int(input_data[1])
    s = int(input_data[2])
    d = int(input_data[3])

    graph = [[] for _ in range(n + 1)]
    idx_u = 4
    idx_v = 4 + m
    
    for _ in range(m):
        u = int(input_data[idx_u])
        v = int(input_data[idx_v])
        
        graph[u].append(v)
        graph[v].append(u)
        
        idx_u += 1
        idx_v += 1

    dist = [-1] * (n + 1)
    queue = deque([d])
    dist[d] = 0
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                queue.append(v)
                
    write = sys.stdout.write
    if dist[s] == -1:
        write("-1\n")
        return

    write(str(dist[s]) + "\n")

    path = [s]
    curr = s
    while curr != d:
        best_v = -1
        for v in graph[curr]:
            if dist[v] == dist[curr] - 1:
                if best_v == -1 or v < best_v:
                    best_v = v
                    
        path.append(best_v)
        curr = best_v

    for val in path:
        write(str(val) + " ")
    write("\n")

if __name__ == '__main__':
    solve()