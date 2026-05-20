import sys
import math
from bisect import bisect_left, bisect_right

input = sys.stdin.readline
write = sys.stdout.write

def merge_sort_revisited(arr):
    if len(arr) <= 1:
        return arr, 0
    
    mid = len(arr) // 2

    left_half, inv_left = merge_sort_revisited(arr[:mid])
    right_half, inv_right = merge_sort_revisited(arr[mid:])
    
    total_inversions = inv_left + inv_right

    # Use binary search to count valid elements since A[j]**2 is not monotonic
    for val in left_half:
        if val > 0:
            root = math.isqrt(val)
            # We want x^2 < val (strictly less)
            limit = root - 1 if root * root == val else root
            
            # Find how many elements fall into the range [-limit, limit]
            count = bisect_right(right_half, limit) - bisect_left(right_half, -limit)
            total_inversions += count

    merged_list = []
    i = 0
    j = 0
    
    while i < len(left_half) and j < len(right_half):
        if left_half[i] <= right_half[j]:
            merged_list.append(left_half[i])
            i += 1
        else:
            merged_list.append(right_half[j])
            j += 1
            
    merged_list.extend(left_half[i:])
    merged_list.extend(right_half[j:])
    
    return merged_list, total_inversions

n_str = input().strip()
if n_str:
    n = int(n_str)
    arr = list(map(int, input().split()))

    sorted_arr, total_pairs = merge_sort_revisited(arr)
    write(str(total_pairs) + "\n")