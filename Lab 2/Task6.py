import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    N = int(input_data[0])
    K = int(input_data[1])

    arr = [int(x) for x in input_data[2 : N + 2]]
    freq = [0] * (N + 1)
    
    left = 0
    distinct_count = 0
    max_len = 0

    for right in range(N):
        current_val = arr[right]

        if freq[current_val] == 0:
            distinct_count += 1
            
        freq[current_val] += 1

        while distinct_count > K:
            left_val = arr[left]
            freq[left_val] -= 1

            if freq[left_val] == 0:
                distinct_count -= 1
                
            left += 1

        max_len = max(max_len, right - left + 1)
        
    print(max_len)

if __name__ == '__main__':
    solve()