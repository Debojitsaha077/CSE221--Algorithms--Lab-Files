import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    N = int(input_data[0])
    M = int(input_data[1])
    K = int(input_data[2])
    
    A = [int(x) for x in input_data[3 : 3+N]]
    B = [int(x) for x in input_data[3+N : 3+N+M]]

    p1 = 0       
    p2 = M - 1      
 
    min_diff = float('inf')
    best_i = -1
    best_j = -1
    
    while p1 < N and p2 >= 0:
        current_sum = A[p1] + B[p2]
        current_diff = abs(current_sum - K)

        if current_diff < min_diff:
            min_diff = current_diff
            best_i = p1 + 1  
            best_j = p2 + 1  

        if current_sum == K:
            break
        elif current_sum < K:
            p1 += 1
        else:
            p2 -= 1
            
    print(f"{best_i} {best_j}")

if __name__ == '__main__':
    solve()