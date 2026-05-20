import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    m = int(input_data[1])
    mat = [ [0]* n for _ in range(n)]

    idx = 2
    for _ in range(m):
        u = int(input_data[idx])
        v = int(input_data[idx + 1])
        w = int(input_data[idx + 2])

        mat[u - 1][v - 1] = w
        idx += 3
        
    write = sys.stdout.write
    for row in mat:
        for val in row:
            write(str(val) + " ")
        write("\n")

if __name__ == '__main__':
    solve()