# Bellman-Ford Algorithm
def bellman_ford(graph, V, source):
    # Step 1: Initialize distances from source to all other vertices as INFINITE
    distances = [float('inf')] * V
    distances[source] = 0

    # Step 2: Relax all edges V-1 times
    for _ in range(V - 1):
        for u, v, weight in graph:
            if distances[u] != float('inf') and distances[u] + weight < distances[v]:
                distances[v] = distances[u] + weight

    # Step 3: Check for negative weight cycles
    for u, v, weight in graph:
        if distances[u] != float('inf') and distances[u] + weight < distances[v]:
            print("Graph contains negative weight cycle")
            return None

    # Step 4: Print the shortest distance to all vertices
    print("Vertex\tDistance from Source")
    for i in range(V):
        print(f"{i}\t{distances[i]}")

# Example usage
# Graph represented as a list of edges (u, v, weight)
# Each edge is a tuple (u, v, weight), where u is the source, v is the destination, and weight is the edge weight
graph = [
    (0, 1, -1),
    (0, 2, 4),
    (1, 2, 3),
    (1, 3, 2),
    (1, 4, 2),
    (3, 2, 5),
    (3, 1, 1),
    (4, 3, -3)
]

V = 5  # Number of vertices
source = 0  # Starting vertex

bellman_ford(graph, V, source)



# ⏱️ Time and Space Complexity
# 🔹 Time Complexity:
# O(V * E), where V is the number of vertices and E is the number of edges.

# V-1 iterations over all edges to relax them.

# 🔹 Space Complexity:
# O(V) for the distances array that stores the shortest distances from the source to each vertex.



#  Key Points:
# Bellman-Ford can handle negative weights.

# It detects negative weight cycles which Dijkstra’s algorithm cannot handle.

# It’s slower than Dijkstra’s (with a time complexity of O(V * E)), but it’s more general.