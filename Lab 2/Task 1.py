import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    N = int(input_data[0])
    S = int(input_data[1])
    
    arr = list(map(int, input_data[2:N+2]))

    left = 0
    right = N - 1

    while left < right:
        current_sum = arr[left] + arr[right]
        
        if current_sum == S:

            print(f"{left + 1} {right + 1}")
            return
        elif current_sum < S:
            left += 1
        else:
            right -= 1

    print("-1")

if __name__ == '__main__':
    solve()