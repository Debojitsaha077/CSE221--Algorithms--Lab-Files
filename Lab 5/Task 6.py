import sys
from collections import deque

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    r = int(input_data[1])
    graph = [[] for _ in range(n + 1)]
    
    idx = 2
    for _ in range(n - 1):
        u = int(input_data[idx])
        v = int(input_data[idx+1])
        graph[u].append(v)
        graph[v].append(u)
        idx += 2

    order = []
    parent = [0]* (n + 1)
    visited = [False] * (n + 1)
    queue = deque([r])
    visited[r] = True
    
    while queue:
        curr = queue.popleft()
        order.append(curr)
        
        for neighbor in graph[curr]:
            if not visited[neighbor]:
                visited[neighbor] = True
                parent[neighbor] = curr
                queue.append(neighbor)

    subtree_size = [1]* (n + 1) 
    for node in reversed(order):
        p = parent[node]
        if p != 0:
            subtree_size[p] += subtree_size[node]

    q = int(input_data[idx])
    idx += 1
    write = sys.stdout.write
    
    for _ in range(q):
        x = int(input_data[idx])
        write(str(subtree_size[x]) + "\n")
        idx += 1

if __name__ == '__main__':
    solve()