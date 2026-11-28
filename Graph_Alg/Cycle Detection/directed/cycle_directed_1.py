#  Cycle Detection in Directed Graph using DFS

def has_cycle_directed(graph, visited, rec_stack, current):
    visited[current] = True
    rec_stack[current] = True

    for neighbor in graph[current]:
        if not visited[neighbor]:
            if has_cycle_directed(graph, visited, rec_stack, neighbor):
                return True
        elif rec_stack[neighbor]:
            return True

    rec_stack[current] = False
    return False

def detect_cycle_directed(n, edges):
    # Create adjacency list
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)

    visited = [False] * n
    rec_stack = [False] * n

    for node in range(n):
        if not visited[node]:
            if has_cycle_directed(graph, visited, rec_stack, node):
                return True
    return False

# Sample input
n = 4
edges = [(0, 1), (1, 2), (2, 0), (3, 2)]  # Contains cycle: 0→1→2→0

print("Cycle detected:" if detect_cycle_directed(n, edges) else "No cycle")

# ⏱️ Time Complexity:
# O(V + E)

# 📦 Space Complexity:
# O(V + E)

#  this is a standard approach for cycle detection in directed graphs using Depth-First Search (DFS). 
# The algorithm uses a recursion stack to keep track of the nodes currently being explored.
#  If we encounter a node that is already in the recursion stack, it means we have found a cycle.