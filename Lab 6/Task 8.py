import sys
import heapq

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    it = iter(input_data)
    out = []

    while True:
        try:
            n_str = next(it)
        except StopIteration:
            break 
            
        N = int(n_str)
        words = []
        unique_chars = set()
        for _ in range(N):
            w = next(it)
            words.append(w)
            unique_chars.update(w)

        adj = {c: set() for c in unique_chars}
        in_degree = {c: 0 for c in unique_chars}
        impossible = False
        for i in range(N - 1):
            w1 = words[i]
            w2 = words[i+1]
            min_len = min(len(w1), len(w2))
            match = True

            for j in range(min_len):
                if w1[j] != w2[j]:
                    u = w1[j]
                    v = w2[j]
                    
                    if v not in adj[u]:
                        adj[u].add(v)
                        in_degree[v] += 1
                    match = False
                    break

            if match and len(w1) > len(w2):
                impossible = True
                break
        if impossible:
            out.append("-1\n")
            continue

        pq = []
        for c in unique_chars:
            if in_degree[c] == 0:
                heapq.heappush(pq, c)

        topo_order = []
        while pq:
            u = heapq.heappop(pq)
            topo_order.append(u)

            for v in adj[u]:
                in_degree[v] -= 1
                if in_degree[v] == 0:
                    heapq.heappush(pq, v)
        if len(topo_order) == len(unique_chars):
            out.append("".join(topo_order) + "\n")
        else:
            out.append("-1\n")
    sys.stdout.write("".join(out))

if __name__ == '__main__':
    solve()