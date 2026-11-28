import heapq

def dijkstra(graph, V, source):
    # Step 1: Initialize distances and the priority queue
    distances = [float('inf')] * V
    distances[source] = 0
    pq = [(0, source)]  # (distance, vertex)

    while pq:
        current_distance, u = heapq.heappop(pq)

        # If the distance is already greater than the recorded one, skip processing
        if current_distance > distances[u]:
            continue

        # Step 2: Relax all adjacent vertices of u
        for v, weight in graph[u]:
            if distances[u] + weight < distances[v]:
                distances[v] = distances[u] + weight
                heapq.heappush(pq, (distances[v], v))

    # Step 3: Print the shortest distance to each vertex
    print("Vertex\tDistance from Source")
    for i in range(V):
        print(f"{i}\t{distances[i]}")

# Example usage
# Graph represented as an adjacency list: graph[u] = [(v, weight), ...]
graph = {
    0: [(1, 4), (2, 1)],
    1: [(0, 4), (2, 2), (3, 5)],
    2: [(0, 1), (1, 2), (3, 8), (4, 10)],
    3: [(1, 5), (2, 8), (4, 2)],
    4: [(2, 10), (3, 2)]
}

V = 5  # Number of vertices
source = 0  # Starting vertex

dijkstra(graph, V, source)


# 🔹 Time Complexity:
# O((V + E) log V), where V is the number of vertices and E is the number of edges.

# V extractions from the priority queue and E edge relaxations.

# 🔹 Space Complexity:
# O(V + E): The adjacency list takes O(E) space, and the distance array and priority queue take O(V) space.

