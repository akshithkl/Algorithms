# Disjoint Set (Union-Find)
def find(parent, node):
    if parent[node] != node:
        parent[node] = find(parent, parent[node])  # Path compression
    return parent[node]

def union(parent, rank, u, v):
    root_u = find(parent, u)
    root_v = find(parent, v)

    if root_u != root_v:
        if rank[root_u] < rank[root_v]:
            parent[root_u] = root_v
        elif rank[root_u] > rank[root_v]:
            parent[root_v] = root_u
        else:
            parent[root_v] = root_u
            rank[root_u] += 1
        return True
    return False

def kruskal(n, edges):
    # Sort edges by weight
    edges.sort(key=lambda x: x[2])
    
    parent = [i for i in range(n)]
    rank = [0] * n

    mst = []
    total_weight = 0

    for u, v, w in edges:
        if union(parent, rank, u, v):
            mst.append((u, v, w))
            total_weight += w

    return mst, total_weight
n = 4
edges = [
    (0, 1, 10),
    (0, 2, 6),
    (0, 3, 5),
    (1, 3, 15),
    (2, 3, 4)
]

mst, cost = kruskal(n, edges)
print("Edges in MST:", mst)
print("Total Cost:", cost)


# Time Complexity:

# Sorting edges: O(E log E)

# Union-Find operations: approx O(E α(N)) ≈ O(E) (where α is inverse Ackermann function)

# 👉 Total: O(E log E)

# Space Complexity: O(V + E)
# Space for parent and rank arrays: O(V)
# Space for storing MST edges: O(E) in worst case (if all edges are included in MST)
