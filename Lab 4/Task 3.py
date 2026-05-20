import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    mat = [ [0]* n for _ in range(n)]
    idx = 1

    for i in range(n):
        k = int(input_data[idx])
        idx += 1

        for _ in range(k):
            j = int(input_data[idx])
            mat[i][j] = 1
            idx += 1

    write = sys.stdout.write
    for row in mat:
        for val in row:
            write(str(val) + " ")
        write("\n")

if __name__ == '__main__':
    solve()