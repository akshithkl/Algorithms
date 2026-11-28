class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def dfs_tree(root):
    if root:
        print(root.value, end=" ")  # Process current node
        dfs_tree(root.left)  # Recursively visit left subtree
        dfs_tree(root.right)  # Recursively visit right subtree

# Example Binary Tree
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.left = TreeNode(6)
root.right.right = TreeNode(7)

print("\nDFS Traversal (Binary Tree - Preorder):")
dfs_tree(root)  # Output: 1 2 4 5 3 6 7


# Recursive DFS (Binary Tree)
# Time Complexity:

# O(N), where N is the number of nodes in the tree.
# Each node is visited once.
# Space Complexity:

# O(h), where h is the height of the tree.
# Worst case:
# O(N) (for a skewed tree, where recursion depth = N).
# O(log N) (for a balanced binary tree).