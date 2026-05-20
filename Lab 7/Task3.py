import sys
import heapq

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    N = int(input_data[0])
    M = int(input_data[1])

    adj = [[] for _ in range(N + 1)]
    
    idx = 2
    for _ in range(M):
        u = int(input_data[idx])
        v = int(input_data[idx+1])
        w = int(input_data[idx+2])

        adj[u].append((v, w))
        adj[v].append((u, w))
        idx += 3
    dist = [float('inf')] * (N + 1)
    dist[1] = 0

    pq = [(0, 1)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue

        for v, w in adj[u]:
            max_danger = d if d > w else w
            if max_danger < dist[v]:
                dist[v] = max_danger
                heapq.heappush(pq, (max_danger, v))

    result = []
    for i in range(1, N + 1):
        if dist[i] == float('inf'):
            result.append("-1")
        else:
            result.append(str(dist[i]))

    sys.stdout.write(" ".join(result) + "\n")

if __name__ == '__main__':
    solve()