from collections import deque

# ---------------- NODE DEFINITION ----------------
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


# ---------------- BUILD TREE (USING None) ----------------
def build_tree():
    # Level order representation
    # None means NULL
    data = [1, 2, 3, 4, 5, None, None, None, None, None, None]

    if not data or data[0] is None:
        return None

    root = TreeNode(data[0])
    q = deque([root])
    i = 1

    while q and i < len(data):
        node = q.popleft()

        # Left child
        if i < len(data) and data[i] is not None:
            node.left = TreeNode(data[i])
            q.append(node.left)
        i += 1

        # Right child
        if i < len(data) and data[i] is not None:
            node.right = TreeNode(data[i])
            q.append(node.right)
        i += 1

    return root


# ---------------- POSTORDER ----------------
def postorder(root):
    if not root:
        return
    postorder(root.left)
    postorder(root.right)
    print(root.val, end=" ")



# ---------------- MAIN ----------------
root = build_tree()


print("\nPostorder Traversal:")
postorder(root)
