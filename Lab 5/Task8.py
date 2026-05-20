import sys
from collections import deque

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    R = int(input_data[0])
    H = int(input_data[1])

    grid = input_data[2:]
    visited = [[False] * H for _ in range(R)]
    max_diamonds = 0
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    for r in range(R):
        for c in range(H):
            if grid[r][c] != '#' and not visited[r][c]:

                queue = deque([(r, c)])
                visited[r][c] = True
                current_diamonds = 0
                if grid[r][c] == 'D':
                    current_diamonds += 1

                while queue:
                    curr_r, curr_c = queue.popleft()

                    for dr, dc in directions:
                        nr = curr_r + dr
                        nc = curr_c + dc

                        if 0 <= nr < R and 0 <= nc < H:
                            if not visited[nr][nc] and grid[nr][nc] != '#':
                                visited[nr][nc] = True

                                if grid[nr][nc] == 'D':
                                    current_diamonds += 1

                                queue.append((nr, nc))
                if current_diamonds > max_diamonds:
                    max_diamonds = current_diamonds

    write = sys.stdout.write
    write(str(max_diamonds) + "\n")

if __name__ == '__main__':
    solve()