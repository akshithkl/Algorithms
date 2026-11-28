class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

root = TreeNode(10)
root.left = TreeNode(5)
root.right = TreeNode(15)

print(root.val)            # 10
print(root.left.val)       # 5
print(root.right.val)      # 15
