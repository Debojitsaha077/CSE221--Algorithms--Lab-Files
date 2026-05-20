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
    k = int(input_data[4])

    graph = [[] for _ in range(n + 1)]
    
    idx = 5
    for _ in range(m):
        u = int(input_data[idx])
        v = int(input_data[idx+1])
        graph[u].append(v)
        
        idx += 2
        
    def get_shortest_path(start, target):
        if start == target:
            return [start]
            
        visited = [False] * (n + 1)
        parent = [-1] * (n + 1)
        
        queue = deque([start])
        visited[start] = True
        
        while queue:
            curr = queue.popleft()
            if curr == target:
                break
                
            for neighbor in graph[curr]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    parent[neighbor] = curr
                    queue.append(neighbor)
        if not visited[target]:
            return None

        path = []
        curr = target
        while curr != -1:
            path.append(curr)
            curr = parent[curr]

        path.reverse()
        return path

    path1 = get_shortest_path(s, k)
    path2 = get_shortest_path(k, d)
    
    write = sys.stdout.write
    if path1 is None or path2 is None:
        write("-1\n")
        return

    final_path = path1[:-1] + path2
    write(str(len(final_path) - 1) + "\n")

    for val in final_path:
        write(str(val) + " ")
    write("\n")

if __name__ == '__main__':
    solve()