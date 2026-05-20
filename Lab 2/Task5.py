import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    N = int(input_data[0])
    K = int(input_data[1])

    arr = [int(x) for x in input_data[2:N+2]]

    left = 0
    current_sum = 0
    max_len = 0

    for right in range(N):
        current_sum += arr[right]

        while current_sum > K and left <= right:
            current_sum -= arr[left]
            left += 1

        max_len = max(max_len, right - left + 1)       
    print(max_len)

if __name__ == '__main__':
    solve()