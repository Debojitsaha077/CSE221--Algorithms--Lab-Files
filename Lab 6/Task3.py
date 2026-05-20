import sys
from collections import deque

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    it = iter(input_data)
    out = []
    while True:
        try:
            N = int(next(it))

            x1 = int(next(it)) - 1
            y1 = int(next(it)) - 1
            x2 = int(next(it)) - 1
            y2 = int(next(it)) - 1
        except StopIteration:
            break
        if x1 == x2 and y1 == y2:
            out.append("0\n")
            continue

        dist = [-1] * (N * N)
        q = deque([(x1, y1)])
        dist[x1 * N + y1] = 0

        moves = ((-2, -1), (-2, 1), (-1, -2), (-1, 2),
                 (1, -2), (1, 2), (2, -1), (2, 1))
                 
        found = False
        while q:
            cx, cy = q.popleft()
            curr_dist = dist[cx * N + cy]
            
            for dx, dy in moves:
                nx = cx + dx
                ny = cy + dy

                if 0 <= nx < N and 0 <= ny < N:
                    n_idx = nx * N + ny
                    if dist[n_idx] == -1:
                        dist[n_idx] = curr_dist + 1
                        if nx == x2 and ny == y2:
                            out.append(str(dist[n_idx]) + "\n")
                            found = True
                            break
                            
                        q.append((nx, ny))
                        
            if found:
                break
        if not found:
            out.append("-1\n")

    sys.stdout.write("".join(out))

if __name__ == '__main__':
    solve()