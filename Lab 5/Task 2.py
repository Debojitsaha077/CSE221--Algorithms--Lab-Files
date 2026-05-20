import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    n = int(input_data[0])
    m = int(input_data[1])
    graph = [[] for _ in range(n + 1)]

    for i in range(m):
        u = int(input_data[2 + i])
        v = int(input_data[2 + m + i])
        graph[u].append(v)
        graph[v].append(u)

    visited = [False] * (n + 1)
    traversal_order = []

    stack = [1]
    while stack:
        node = stack.pop()
        if visited[node]:
            continue
        visited[node] = True
        traversal_order.append(node)
        for neighbor in reversed(graph[node]):
            if not visited[neighbor]:
                stack.append(neighbor)

    sys.stdout.write(" ".join(map(str, traversal_order)) + "\n")

if __name__ == '__main__':
    solve()