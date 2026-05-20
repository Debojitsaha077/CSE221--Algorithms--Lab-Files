import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    x = int(input_data[1])
    y = int(input_data[2])
    
    valid_moves = []

    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx == 0 and dy == 0:
                continue
            nx = x + dx
            ny = y + dy

            if 1 <= nx <= n and 1 <= ny <= n:
                valid_moves.append((nx, ny))
                
    print(len(valid_moves))

    for nx, ny in valid_moves:
        print(f"{nx} {ny}")

if __name__ == '__main__':
    solve()