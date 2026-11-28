# 1️⃣ Dijkstra’s Algorithm (Shortest Path)
# Finds the shortest path from a single source node to all other nodes in a weighted graph.
# Time Complexity: O((V + E) log V) (Using a priority queue)

import heapq

def dijkstra(graph, start):
    pq = [(0, start)]  # (distance, node)
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    
    while pq:
        cur_dist, node = heapq.heappop(pq)
        
        # If the distance is greater than the recorded shortest distance, skip
        if cur_dist > distances[node]:
            continue
        
        for neighbor, weight in graph[node]:
            distance = cur_dist + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
    
    return distances

graph = {
    'A': [('B', 4), ('C', 1)],
    'B': [('A', 4), ('C', 2)],
    'C': [('A', 1), ('B', 2)]
}

print(dijkstra(graph, 'A'))  # {'A': 0, 'B': 3, 'C': 1}



# Start from node 'A'.

# Pick the shortest reachable node and update its neighbors.

# Use a min-heap (priority queue) to always expand the shortest path first.

# Time Complexity: O((V + E) log V)

# Space Complexity: O(V + E)

# These complexities reflect the worst-case behavior for Dijkstra's algorithm using a priority queue (min-heap) for graph representations like adjacency lists.