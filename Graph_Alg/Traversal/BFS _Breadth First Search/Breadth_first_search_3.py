from collections import deque

def bfs(graph, start):
    visited = set()          # to store visited nodes
    queue = deque([start])   # initialize queue with start node
    visited.add(start)

    bfs_order = []           # to store BFS traversal order

    while queue:
        node = queue.popleft()
        bfs_order.append(node)

        # explore all neighbours
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

    return bfs_order


# Example usage
graph = {
    0: [1, 2],
    1: [2, 3],
    2: [4],
    3: [4],
    4: []
}

print("BFS Traversal:", bfs(graph, 0))

# Breadth-First Search (BFS) implementation for graph traversal
# Time Complexity: O(V + E) where V is number of vertices and E is number
# Space Complexity: O(V) for the visited set and queue
