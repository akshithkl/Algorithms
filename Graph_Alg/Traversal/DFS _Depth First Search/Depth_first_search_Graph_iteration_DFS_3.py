# DFS with iterative -O(V + E) where V is the number of nodes and E is the number of edges

def dfs_iterative(source):
    source = 0    # node
    seen  = set()
    seen.add(source)

    stack = [source]

    while stack:
        node = stack.pop()
        print(node)
        
        for nei_node in range(len(M[node])):
            if M[node][nei_node] == 1 and nei_node not in seen:
                seen.add(nei_node)
                stack.append(nei_node)

# Build the graph

# 1. Array of Edges (Directed)  [Start, End]

n = 8 
A = [[0,1], [1, 2], [0, 3], [3, 4], [3, 6], [3, 7], [4, 2], [5, 2]]

#  Convert Array of Edges -> Adjacency Matrix

M = []
for i in range(n):
    M.append([0] * n)
    

for u, v in A:  # starting vertex u, ending vertex v
     M[u][v] = 1
     

# Uncomment the following line if the graph is undirected
#  M[v][u]


print(dfs_iterative(0)) 