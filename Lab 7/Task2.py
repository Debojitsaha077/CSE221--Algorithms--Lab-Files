import sys
import heapq

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    N = int(input_data[0])
    M = int(input_data[1])
    S = int(input_data[2])
    T = int(input_data[3])

    adj = [[] for _ in range(N + 1)]
    
    idx = 4
    for _ in range(M):
        u = int(input_data[idx])
        v = int(input_data[idx+1])
        w = int(input_data[idx+2])
        adj[u].append((v, w))
        idx += 3

    def dijkstra(start_node):
        dist = [float('inf')] * (N + 1)
        dist[start_node] = 0
        pq = [(0, start_node)]
        
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue

            for v, w in adj[u]:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    heapq.heappush(pq, (dist[v], v))
                    
        return dist

    distA = dijkstra(S)
    distB = dijkstra(T)
    
    min_time = float('inf')
    best_node = -1
    
    for i in range(1, N + 1):
        if distA[i] != float('inf') and distB[i] != float('inf'):
            current_max_time = max(distA[i], distB[i])

            if current_max_time < min_time:
                min_time = current_max_time
                best_node = i
            elif current_max_time == min_time:
                if best_node == -1 or i < best_node:
                    best_node = i

    if best_node == -1:
        sys.stdout.write("-1\n")
    else:
        sys.stdout.write(f"{min_time} {best_node}\n")

if __name__ == '__main__':
    solve()