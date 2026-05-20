import sys
sys.setrecursionlimit(2000)

input = sys.stdin.readline
write = sys.stdout.write

class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def solve():

    n_str = input().strip()
    if not n_str:
        return
    n = int(n_str)
    in_order = list(map(int, input().split()))
    post_order = list(map(int, input().split()))

    in_map = {val: idx for idx, val in enumerate(in_order)}
    post_idx = [n - 1]
    
    def build_tree(in_start, in_end):
        if in_start > in_end:
            return None

        root_val = post_order[post_idx[0]]
        post_idx[0] -= 1

        node = TreeNode(root_val)
        in_root_idx = in_map[root_val]

        node.right = build_tree(in_root_idx + 1, in_end)
        node.left = build_tree(in_start, in_root_idx - 1)
        
        return node

    root = build_tree(0, n - 1)
    pre_order_result = []
    
    def get_pre_order(node):
        if not node:
            return
        pre_order_result.append(str(node.val))
        get_pre_order(node.left)
        get_pre_order(node.right)
        
    get_pre_order(root)
    write(" ".join(pre_order_result) + "\n")

if __name__ == '__main__':
    solve()