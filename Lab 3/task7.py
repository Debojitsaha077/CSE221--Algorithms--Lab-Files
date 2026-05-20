import sys

# Increase recursion depth just in case for deeper trees
sys.setrecursionlimit(2000)

input = sys.stdin.readline
write = sys.stdout.write

def solve():
    # Read N
    n_str = input().strip()
    if not n_str:
        return
    n = int(n_str)
    
    # Read the traversals
    in_order = list(map(int, input().split()))
    pre_order = list(map(int, input().split()))
    
    # Map each value to its index in the in_order list for O(1) lookups
    in_map = {val: idx for idx, val in enumerate(in_order)}
    
    post_order = []
    
    # We use a mutable list for the index to keep track of our position in pre_order across recursive calls
    pre_idx = [0] 
    
    def build_post_order(in_start, in_end):
        # Base case: if the range is invalid, this subtree is empty
        if in_start > in_end:
            return
        
        # 1. Identify the current root from pre_order and increment our pointer
        root_val = pre_order[pre_idx[0]]
        pre_idx[0] += 1
        
        # 2. Find where this root splits the in_order array
        in_root_idx = in_map[root_val]
        
        # 3. Recursively build the Left Subtree
        build_post_order(in_start, in_root_idx - 1)
        
        # 4. Recursively build the Right Subtree
        build_post_order(in_root_idx + 1, in_end)
        
        # 5. For Post-order, we append the root AFTER processing both children
        post_order.append(str(root_val))
        
    # Start the recursion with the full in_order array boundaries
    build_post_order(0, n - 1)
    
    # Write the resulting post_order traversal as a space-separated string
    write(" ".join(post_order) + "\n")

if __name__ == '__main__':
    solve()