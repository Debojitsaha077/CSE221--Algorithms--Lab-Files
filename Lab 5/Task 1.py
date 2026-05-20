import sys
from collections import deque

def solve():

    input_data = sys.stdin.read().split()
    if not input_data:
        return

    N = int(input_data[0])
    M = int(input_data[1])
    
    graph = [[] for _ in range(N + 1)]
    
    idx = 2
    for _ in range(M):
        u = int(input_data[idx])
        v = int(input_data[idx+1])
        
        graph[u].append(v)
        graph[v].append(u)
        
        idx += 2

    visited = [False] * (N + 1)
    queue = deque([1])
    visited[1] = True
    traversal_order = []
    
    while queue:
        current = queue.popleft()
        traversal_order.append(current)

        for neighbor in graph[current]:
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)

    print(*(traversal_order))

if __name__ == '__main__':
    solve()