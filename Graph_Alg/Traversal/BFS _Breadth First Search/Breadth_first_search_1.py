# 3️⃣ Breadth-First Search (BFS)
# Explores nodes level by level.
# Time Complexity: O(V + E)

from collections import deque

def bfs(graph, start):
    queue = deque([start])
    visited = set()
    
    while queue:
        node = queue.popleft()
        
        if node in visited:
            continue
        
        print(node, end=" ")  # Process node
        visited.add(node)
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append(neighbor)

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C']
}

bfs(graph, 'A')  # Output: A B C D E F


# Uses a queue (FIFO).
# Processes nodes level by level.