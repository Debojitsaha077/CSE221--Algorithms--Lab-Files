import sys

input = sys.stdin.readline
write = sys.stdout.write

def merge(a, b):
    merged_list = []
    i = 0
    j = 0
    inversions = 0
    
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            merged_list.append(a[i])
            i += 1
        else:
            merged_list.append(b[j])
            inversions += (len(a) - i)
            j += 1
            
    merged_list.extend(a[i:])
    merged_list.extend(b[j:])
    
    return merged_list, inversions

def merge_s(arr):
    if len(arr) <= 1:
        return arr, 0
    
    mid = len(arr) // 2
    
    a1, inv1 = merge_s(arr[:mid])
    a2, inv2 = merge_s(arr[mid:])
    
    merged_arr, split_inv = merge(a1, a2)
    
    total_inversions = inv1 + inv2 + split_inv
    
    return merged_arr, total_inversions

n = int(input())
arr = list(map(int, input().split()))

sorted_arr, total_inv = merge_s(arr)

write(str(total_inv) + "\n")

for i in range(n):
    write(str(sorted_arr[i]) + " ")
write("\n")