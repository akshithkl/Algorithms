#  Cycle Detection in Undirected Graph using DFS

def has_cycle_undirected(graph, visited, current, parent):
    visited[current] = True
    for neighbor in graph[current]:
        if not visited[neighbor]:
            if has_cycle_undirected(graph, visited, neighbor, current):
                return True
        elif neighbor != parent:
            return True
    return False

def detect_cycle_undirected(n, edges):
    # Create adjacency list
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    visited = [False] * n

    for node in range(n):
        if not visited[node]:
            if has_cycle_undirected(graph, visited, node, -1):
                return True
    return False

# Sample input
n = 5
edges = [(0, 1), (1, 2), (2, 0), (3, 4)]  # Contains cycle between 0-1-2

print("Cycle detected:" if detect_cycle_undirected(n, edges) else "No cycle")



# ⏱️ Time Complexity:
# O(V + E) where V is number of vertices, E is number of edges.

# 📦 Space Complexity:
# O(V + E) for adjacency list + visited array.