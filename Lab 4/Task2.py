import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    m = int(input_data[1])
    adj_list = [[] for _ in range(n + 1)]

    u_start = 2
    v_start = 2 + m          
    w_start = 2 + (2 * m)

    for i in range(m):
        u = int(input_data[u_start + i])
        v = int(input_data[v_start + i])
        w = int(input_data[w_start + i])

        adj_list[u].append((v, w))

    write = sys.stdout.write
    for i in range(1, n + 1):
        write(str(i) + ":")

        for v, w in adj_list[i]:
            write(" (" + str(v) + "," + str(w) + ")")
        write("\n")

if __name__ == '__main__':
    solve()