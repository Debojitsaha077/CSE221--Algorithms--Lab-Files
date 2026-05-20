import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    it = iter(input_data)
    out = []
    while True:
        try:
            N_str = next(it)
        except StopIteration:
            break
            
        N = int(N_str)
        adj = [[] for _ in range(N + 1)]

        for _ in range(N - 1):
            u = int(next(it))
            v = int(next(it))
            adj[u].append(v)
            adj[v].append(u)

        def bfs(start_node):
            dist = [-1] * (N + 1)
            q = [start_node]
            dist[start_node] = 0
            head = 0
            farthest_node = start_node
            max_d = 0

            while head < len(q):
                u = q[head]
                head += 1

                for v in adj[u]:
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        q.append(v)

                        if dist[v] > max_d:
                            max_d = dist[v]
                            farthest_node = v
                            
            return farthest_node, max_d
        
        node_A, _ = bfs(1)
        node_B, diameter = bfs(node_A)
        out.append(f"{diameter}\n{node_A} {node_B}\n")

    sys.stdout.write("".join(out))

if __name__ == '__main__':
    solve()