import sys
from collections import deque

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    m = int(input_data[1])

    graph = [[] for _ in range(n + 1)]
    in_degree = [0]* (n + 1)
    
    idx = 2
    for _ in range(m):
        u = int(input_data[idx])
        v = int(input_data[idx+1])

        graph[u].append(v)
        in_degree[v] += 1
        idx += 2

    queue = deque()
    for i in range(1, n + 1):
        if in_degree[i] == 0:
            queue.append(i)
            
    visited_count = 0

    while queue:
        curr = queue.popleft()
        visited_count += 1

        for neighbor in graph[curr]:
            in_degree[neighbor] -= 1

            if in_degree[neighbor] == 0:
                queue.append(neighbor)
                
    write = sys.stdout.write
    if visited_count == n:
        write("NO\n")
    else:
        write("YES\n")

if __name__ == '__main__':
    solve()