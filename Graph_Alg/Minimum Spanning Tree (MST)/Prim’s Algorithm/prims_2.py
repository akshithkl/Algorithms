# Number of vertices
V = 6

def selectMinVertex(value, setMST):
    minimum = float('inf')
    vertex = -1
    for i in range(V):
        if not setMST[i] and value[i] < minimum:
            vertex = i
            minimum = value[i]
    return vertex

def findMST(graph):
    parent = [-1] * V  # Stores MST
    value = [float('inf')] * V  # Used for edge relaxation
    setMST = [False] * V  # TRUE -> Vertex is included in MST

    # Starting point as Node-0
    parent[0] = -1  # Start node has no parent
    value[0] = 0  # Start node has value=0 to get picked first

    # Form MST with (V-1) edges
    for _ in range(V-1):
        # Select the best Vertex by applying greedy method
        U = selectMinVertex(value, setMST)
        setMST[U] = True  # Include new Vertex in MST

        # Relax adjacent vertices (not yet included in MST)
        for j in range(V):
            # 3 conditions to relax:
            # 1. Edge is present from U to j
            # 2. Vertex j is not included in MST
            # 3. Edge weight is smaller than current edge weight
            if graph[U][j] != 0 and not setMST[j] and graph[U][j] < value[j]:
                value[j] = graph[U][j]
                parent[j] = U

    # Print MST
    for i in range(1, V):
        print(f"U->V: {parent[i]}->{i}  wt = {graph[parent[i]][i]}")

# Example graph
graph = [
    [0, 4, 6, 0, 0, 0],
    [4, 0, 6, 3, 4, 0],
    [6, 6, 0, 1, 8, 0],
    [0, 3, 1, 0, 2, 3],
    [0, 4, 8, 2, 0, 7],
    [0, 0, 0, 3, 7, 0]
]

findMST(graph)


# Time Complexity:
# Selecting the minimum vertex in each iteration takes O(V).

# The for loop iterates V-1 times (since there are V-1 edges in an MST).

# The inner loop runs V times for each vertex to relax the edges.

# Thus, the total time complexity is:

# O(V^2) (for graph represented as an adjacency matrix).

# 🔹 Space Complexity:
# We need arrays for parent, value, and setMST of size V.

# The graph itself uses O(V^2) space for an adjacency matrix.

# So, the space complexity is:

# O(V^2) (for adjacency matrix) + O(V) (for auxiliary arrays) = O(V^2).

