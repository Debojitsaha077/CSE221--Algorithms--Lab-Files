import sys
from collections import deque

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    m = int(input_data[1])
    q = int(input_data[2])
    
    graph = [[] for _ in range(n + 1)]
    
    idx = 3
    for _ in range(m):
        u = int(input_data[idx])
        v = int(input_data[idx+1])
        graph[u].append(v)
        graph[v].append(u)
        
        idx += 2

    component = [0] * (n + 1)
    current_component_id = 1
    for i in range(1, n + 1):
        if component[i] == 0:
            queue = deque([i])
            component[i] = current_component_id

            while queue:
                node = queue.popleft()
                for neighbor in graph[node]:
                    if component[neighbor] == 0:
                        component[neighbor] = current_component_id
                        queue.append(neighbor)

            current_component_id += 1    
    write = sys.stdout.write

    for _ in range(q):
        x = int(input_data[idx])
        y = int(input_data[idx+1])
        idx += 2
        
        if component[x] == component[y]:
            write("YES\n")
        else:
            write("NO\n")

if __name__ == '__main__':
    solve()