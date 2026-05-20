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

    weights = [0] * (N + 1)
    for i in range(1, N + 1):
        weights[i] = int(input_data[3 + i])

    adj = [[] for _ in range(N + 1)]
    idx = 4 + N
    for _ in range(M):
        u = int(input_data[idx])
        v = int(input_data[idx+1])
        adj[u].append(v)
        idx += 2

    dist = [float('inf')] * (N + 1)
    dist[S] = weights[S]
    pq = [(weights[S], S)]

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue

        if u == D:
            break
        for v in adj[u]:
            new_d = d + weights[v]
            if new_d < dist[v]:
                dist[v] = new_d
                heapq.heappush(pq, (new_d, v))

    if dist[D] == float('inf'):
        sys.stdout.write("-1\n")
    else:
        sys.stdout.write(str(dist[D]) + "\n")

if __name__ == '__main__':
    solve()