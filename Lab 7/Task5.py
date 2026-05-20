import sys
import heapq

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    N = int(input_data[0])
    M = int(input_data[1])
    adj = [[] for _ in range(N + 1)]

    u_start = 2
    v_start = 2 + M
    w_start = 2 + 2 * M

    for i in range(M):
        u = int(input_data[u_start + i])
        v = int(input_data[v_start + i])
        w = int(input_data[w_start + i])
        adj[u].append((v, w))

    dist = [[float('inf')] * 2 for _ in range(N + 1)]
    dist[1][0] = 0
    dist[1][1] = 0
    
    pq = [(0, 1, 0), (0, 1, 1)]
    while pq:
        d, u, p = heapq.heappop(pq)

        if u == N:
            sys.stdout.write(str(d) + "\n")
            return
        if d > dist[u][p]:
            continue

        for v, w in adj[u]:
            edge_parity = w % 2
            if edge_parity != p:
                new_d = d + w
                if new_d < dist[v][edge_parity]:
                    dist[v][edge_parity] = new_d
                    heapq.heappush(pq, (new_d, v, edge_parity))

    sys.stdout.write("-1\n")

if __name__ == '__main__':
    solve()