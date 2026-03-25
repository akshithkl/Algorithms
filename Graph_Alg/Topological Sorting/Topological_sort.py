# 5️⃣ Topological Sorting (Kahn's Algorithm - BFS)
# Used for Directed Acyclic Graphs (DAGs) to order tasks.
# Time Complexity: O(V + E)

from collections import deque

def topological_sort(graph):
    in_degree = {node: 0 for node in graph}
    
    for node in graph:
        for neighbor in graph[node]:
            in_degree[neighbor] += 1
    
    queue = deque([node for node in graph if in_degree[node] == 0])
    order = []
    
    while queue:
        node = queue.popleft()
        order.append(node)
        
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    return order

graph = {
    'A': ['C'],
    'B': ['C', 'D'],
    'C': ['E'],
    'D': ['F'],
    'E': ['H', 'F'],
    'F': ['G'],
    'G': [],
    'H': []
}

print(topological_sort(graph))  # Valid Order: ['A', 'B', 'C', 'D', 'E', 'H', 'F', 'G']


# Finds dependencies (tasks that must be done first).

# Processes nodes with 0 incoming edges first.


# Time Complexity:
# O(V + E), where:

# V is the number of vertices (nodes).

# E is the number of edges.

# The algorithm processes each vertex and each edge once.

# Space Complexity:
# O(V + E), where:

# We store the graph, the in-degree dictionary, and the queue, each taking O(V) space.

# The total space required is proportional to the number of nodes and edges in the graph.

