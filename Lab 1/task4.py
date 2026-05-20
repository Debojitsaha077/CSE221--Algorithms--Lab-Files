t = int(input())

for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))

    is_non_decreasing = True

    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            is_non_decreasing = False
            break

    if is_non_decreasing:
        print("YES")
    else:
        print("NO")