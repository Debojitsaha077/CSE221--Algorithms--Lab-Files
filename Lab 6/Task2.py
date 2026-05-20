import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    N = int(input_data[0])
    M = int(input_data[1])
    adj = [[] for _ in range(N + 1)]

    it = iter(input_data[2:])
    for _ in range(M):
        u = int(next(it))
        v = int(next(it))
        adj[u].append(v)
        adj[v].append(u)
        
    visited = [False] * (N + 1)
    color = [-1] * (N + 1)
    
    max_possible = 0
    for i in range(1, N + 1):
        if not visited[i]:
            q = [i]
            visited[i] = True
            color[i] = 0
            
            cnt0 = 0
            cnt1 = 0
            
            head = 0
            while head < len(q):
                u = q[head]
                head += 1

                if color[u] == 0:
                    cnt0 += 1
                else:
                    cnt1 += 1

                for v in adj[u]:
                    if not visited[v]:
                        visited[v] = True
                        color[v] = 1 - color[u]
                        q.append(v)

            max_possible += max(cnt0, cnt1)
            
    sys.stdout.write(str(max_possible) + '\n')

if __name__ == '__main__':
    solve()