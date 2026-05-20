def ancient_sort(n, arr):

    swapped = True
    
    while swapped:
        swapped = False
        
        for i in range(n - 1):
            same_parity = (arr[i] % 2) == (arr[i + 1] % 2)

            if same_parity and arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
    
    return arr

n = int(input())
arr = list(map(int, input().split()))

result = ancient_sort(n, arr)

print(' '.join(map(str, result)))