# 2️⃣ Prim’s Algorithm (Minimum Spanning Tree - MST)
# Finds the minimum cost to connect all nodes in a graph.
# Time Complexity: O((V + E) log V)

import heapq

def prim(graph):
    start = next(iter(graph))  # Pick any node as starting point
    mst = []
    visited = set()
    pq = [(0, start, None)]  # (weight, node, parent)
    
    while pq:
        weight, node, parent = heapq.heappop(pq)
        
        if node in visited:
            continue
        
        visited.add(node)
        if parent is not None:
            mst.append((parent, node, weight))
        
        for neighbor, w in graph[node]:
            if neighbor not in visited:
                heapq.heappush(pq, (w, neighbor, node))
    
    return mst

graph = {
    'A': [('B', 4), ('C', 1)],
    'B': [('A', 4), ('C', 2)],
    'C': [('A', 1), ('B', 2)]
}

print(prim(graph))


# Start from any node.

# Use a priority queue to always pick the smallest edge that connects to an unvisited node.

# Add that edge to the MST.