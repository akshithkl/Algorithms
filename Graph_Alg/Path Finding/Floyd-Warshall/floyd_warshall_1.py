def floyd_warshall(graph, V):
    # Initialize the distance matrix with infinity and 0 for the diagonal
    dist = [[float('inf')] * V for _ in range(V)]
    
    # Set the distance from a vertex to itself as 0
    for i in range(V):
        dist[i][i] = 0
    
    # Initialize the distances based on the given graph
    for u in range(V):
        for v, weight in graph[u]:
            dist[u][v] = weight
    
    # Update the distance matrix using the Floyd-Warshall algorithm
    for k in range(V):
        for i in range(V):
            for j in range(V):
                if dist[i][j] > dist[i][k] + dist[k][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    
    return dist

# Example usage:
# Graph represented as an adjacency list (u, v, weight)
graph = {
    0: [(1, 3), (2, 8), (3, -4)],
    1: [(0, 3), (2, 1), (3, 7)],
    2: [(0, 8), (1, 1), (3, 2)],
    3: [(0, -4), (1, 7), (2, 2)]
}

V = 4  # Number of vertices
distances = floyd_warshall(graph, V)

# Print the shortest distance matrix
print("Shortest path matrix:")
for row in distances:
    print(row)


# Time Complexity:
# O(V³): The algorithm has three nested loops, each running from 0 to V-1. Therefore, the time complexity is O(V³), where V is the number of vertices in the graph.

# Space Complexity:
# O(V²): The algorithm uses a 2D distance matrix (dist) to store the shortest path distances between all pairs of vertices. The matrix has V x V entries, so the space complexity is O(V²).

# Summary:
# Time Complexity: O(V³)

# Space Complexity: O(V²)