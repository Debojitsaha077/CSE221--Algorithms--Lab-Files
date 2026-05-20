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
    idx = 4
    
    for _ in range(M):
        u = int(input_data[idx])
        v = int(input_data[idx+1])
        w = int(input_data[idx+2])
        adj[u].append((v, w))
        adj[v].append((u, w))
        idx += 3

    dist1 = [float('inf')] * (N + 1)
    dist2 = [float('inf')] * (N + 1)
    dist1[S] = 0

    pq = [(0, S)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist2[u]:
            continue

        for v, w in adj[u]:
            new_d = d + w
            if new_d < dist1[v]:
                dist2[v] = dist1[v]
                dist1[v] = new_d
                heapq.heappush(pq, (new_d, v))
                
                if dist2[v] != float('inf'):
                    heapq.heappush(pq, (dist2[v], v))

            elif dist1[v] < new_d < dist2[v]:
                dist2[v] = new_d
                heapq.heappush(pq, (new_d, v))

    if dist2[D] == float('inf'):
        sys.stdout.write("-1\n")
    else:
        sys.stdout.write(str(dist2[D]) + "\n")

if __name__ == '__main__':
    solve()