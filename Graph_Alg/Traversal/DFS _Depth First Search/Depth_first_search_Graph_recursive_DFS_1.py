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
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

print("DFS Traversal (Recursive):")
dfs(graph, 'A')  # Output: A B D E F C


# Iterative DFS (Graph)
# Time Complexity:

# O(V + E) (same as recursive).
# Space Complexity:

# O(V) for the explicit stack (since at most, all vertices could be stored in the stack in the worst case).
# O(V + E) if adjacency list representation is stored separately.