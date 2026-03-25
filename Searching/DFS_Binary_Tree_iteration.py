def dfs_tree_iterative(root):
    if not root:
        return
    
    stack = [root]
    while stack:
        node = stack.pop()
        print(node.value, end=" ")

        if node.right:  # Push right child first so left is processed first
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

print("\nDFS Traversal (Binary Tree - Iterative):")
dfs_tree_iterative(root)  # Output: 1 2 4 5 3 6 7



# Iterative DFS (Binary Tree)
# Time Complexity:

# O(N) (same as recursive).
# Space Complexity:

# O(h) (explicit stack usage).
# Worst case:
# O(N) (for a skewed tree).
# O(log N) (for a balanced tree).