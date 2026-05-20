import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    m = int(input_data[1])
    k = int(input_data[2])
    if k == 0:
        print("NO")
        return

    knights = set()
    idx = 3
    for _ in range(k):
        x = int(input_data[idx])
        y = int(input_data[idx + 1])
        knights.add((x, y))
        idx += 2

    moves = [
        (2, 1), (2, -1), (-2, 1), (-2, -1),
        (1, 2), (1, -2), (-1, 2), (-1, -2)
    ]
    
    for x, y in knights:
        for dx, dy in moves:
            nx = x + dx
            ny = y + dy

            if (nx, ny) in knights:
                print("YES")
                return

    print("NO")

if __name__ == '__main__':
    solve()