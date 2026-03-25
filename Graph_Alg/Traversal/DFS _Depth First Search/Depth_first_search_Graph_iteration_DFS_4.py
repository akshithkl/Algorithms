def dfs_iterative(graph, start):
    visited = set()
    stack = [start]

    while stack:
        node = stack.pop()
        if node not in visited:
            print(node, end=" ")
            visited.add(node)
            stack.extend(graph[node])  
# Example Graph
graph = {
    1: [3, 4],
    2: [5],
    3: [1,2],
    4: [1, 6, 7],
    5: [2],
    6: [4, 7],
    7: [4, 6]
}

print("\nDFS Traversal (Iterative):")
dfs_iterative(graph, 1)  # Expected Output: A C F B E D or similar depending on order



# 2. DFS for Trees (Recursive & Iterative)

# Time Complexity
# O(N) where N is the number of nodes in the tree
# Every node is visited exactly once.
# Space Complexity
# Recursive DFS:

# O(H) where H is the height of the tree
# Worst case for a skewed tree: O(N)
# Balanced tree: O(log N)
# Iterative DFS:

# O(H) due to stack usage (same as recursion)


# | Version       | Time Complexity | Space Complexity        | Notes                                 |
# | ------------- | --------------- | ----------------------- | ------------------------------------- |
# | DFS on Graph  | `O(V + E)`      | `O(V)`                  | `V` = nodes, `E` = edges              |
# | DFS on Tree   | `O(N)`          | `O(H)`                  | `H` = height of tree                  |
# | Recursive DFS | `O(N)`          | `O(H)` (call stack)     | Worst: `O(N)` for skewed tree         |
# | Iterative DFS | `O(N)`          | `O(H)` (explicit stack) | Same as recursion but avoids overflow |
