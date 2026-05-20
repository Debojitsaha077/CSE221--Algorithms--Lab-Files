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
        M = int(next(it))
        S = int(next(it))
        Q = int(next(it))

        adj = [[] for _ in range(N + 1)]
        for _ in range(M):
            u = int(next(it))
            v = int(next(it))
            adj[u].append(v)
            adj[v].append(u)

        sources = []
        for _ in range(S):
            sources.append(int(next(it)))

        destinations = []
        for _ in range(Q):
            destinations.append(int(next(it)))

        dist = [-1] * (N + 1)
        q = []
        for s in sources:
            if dist[s] == -1:
                dist[s] = 0
                q.append(s)
                
        head = 0
        while head < len(q):
            u = q[head]
            head += 1
            curr_dist = dist[u]

            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = curr_dist + 1
                    q.append(v)

        ans = []
        for dest in destinations:
            ans.append(str(dist[dest]))

        out.append(" ".join(ans) + "\n")
    sys.stdout.write("".join(out))

if __name__ == '__main__':
    solve()