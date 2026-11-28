def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()  # Initialize visited nodes set

    visited.add(start)
    print(start, end=" ")  # Print the current node

    for neighbor in graph[start]:  # Visit all adjacent nodes
        if neighbor not in visited:
            dfs(graph, neighbor, visited)

# Example Graph (Adjacency List)
graph = {
    1: [2, 3, 4],
    2: [1, 3, 5],
    3: [1, 2],
    4: [1, 6, 7],
    5: [2],
    6: [4, 7],
    7: [4, 6]
}

print("DFS Traversal (Recursive):")
dfs(graph, 1)  


# | **Algorithm Approach**  | **Description**                                      |
# |-------------------------|------------------------------------------------------|
# | Recursive DFS          | Uses system call stack for traversal                  |
# | Iterative DFS          | Uses an explicit stack data structure for traversal   |
# Time Complexity:  
# O(V + E) where V is number of vertices and E is number of edges

# Space Complexity:
# O(V) for the visited set and recursion stack
