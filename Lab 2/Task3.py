import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    x = int(input_data[1])

    if n < 3:
        print("-1")
        return

    arr = []
    for i in range(n):
        arr.append((int(input_data[2+i]), i + 1))

    arr.sort(key=lambda item: item[0])

    for i in range(n - 2):
        val_i, original_idx_i = arr[i]
        target = x - val_i
        
        left = i + 1
        right = n - 1
        
        while left < right:
            current_sum = arr[left][0] + arr[right][0]
            if current_sum == target:
                print(f"{original_idx_i} {arr[left][1]} {arr[right][1]}")
                return
            elif current_sum < target:
                left += 1
            else:
                right -= 1

    print("-1")

if __name__ == '__main__':
    solve()