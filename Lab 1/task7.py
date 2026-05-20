import sys

sys.setrecursionlimit(5000)
def solve():

    input_data = sys.stdin.read().split()  
    if not input_data:
        return
    iterator = iter(input_data)
  
    try:
        num_test_cases = int(next(iterator))
    except StopIteration:
        return

    for _ in range(num_test_cases):
        try:
            n = int(next(iterator))
            ids = []
            for _ in range(n):
                ids.append(int(next(iterator)))

            marks = []
            for _ in range(n):
                marks.append(int(next(iterator)))

            students = []
            for i in range(n):
                students.append({
                    'id': ids[i], 
                    'mark': marks[i], 
                    'orig_idx': i
                })

            def merge_lists(left, right):
                result = []
                i = 0
                j = 0
                while i < len(left) and j < len(right):
                    l = left[i]
                    r = right[j]
                    pick_left = False
                    
                    if l['mark'] > r['mark']:
                        pick_left = True
                    elif l['mark'] == r['mark']:
                        if l['id'] < r['id']:
                            pick_left = True
                    
                    if pick_left:
                        result.append(l)
                        i += 1
                    else:
                        result.append(r)
                        j += 1
                        
                result.extend(left[i:])
                result.extend(right[j:])
                return result

            def perform_ordering(arr):
                if len(arr) <= 1:
                    return arr
                
                mid = len(arr) // 2
                left_half = perform_ordering(arr[:mid])
                right_half = perform_ordering(arr[mid:])
                
                return merge_lists(left_half, right_half)

            target_arr = perform_ordering(students)

            pos_map = [0] * n
            for i in range(n):

                pos_map[target_arr[i]['orig_idx']] = i
            
            visited = [False] * n
            min_swaps = 0
            
            for i in range(n):
                if visited[i] or pos_map[i] == i:
                    visited[i] = True 
                    continue

                cycle_len = 0
                curr = i
                while not visited[curr]:
                    visited[curr] = True
                    curr = pos_map[curr]
                    cycle_len += 1

                if cycle_len > 0:
                    min_swaps += (cycle_len - 1)

            print(f"Minimum swaps: {min_swaps}")
            for s in target_arr:
                print(f"ID: {s['id']} Mark: {s['mark']}")

        except StopIteration:
            break

if __name__ == '__main__':
    solve()