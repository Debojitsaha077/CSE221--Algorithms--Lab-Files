import sys
import heapq

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    N = int(input_data[0])
    M = int(input_data[1])
    S = int(input_data[2])
    D = int(input_data[3])

    adj = [[] for _ in range(N + 1)]
    
    u_start = 4
    v_start = 4 + M
    w_start = 4 + 2 * M

    for i in range(M):
        u = int(input_data[u_start + i])
        v = int(input_data[v_start + i])
        w = int(input_data[w_start + i])
        adj[u].append((v, w))

    dist = [float('inf')] * (N + 1)
    parent = [-1] * (N + 1)
    
    dist[S] = 0
    pq = [(0, S)]
    
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue

        if u == D:
            break

        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
                heapq.heappush(pq, (dist[v], v))

    if dist[D] == float('inf'):
        sys.stdout.write("-1\n")
    else:
        path = []
        curr = D
        while curr != -1:
            path.append(curr)
            curr = parent[curr]
            
        path.reverse()

        sys.stdout.write(str(dist[D]) + "\n")
        sys.stdout.write(" ".join(map(str, path)) + "\n")

if __name__ == '__main__':
    solve()