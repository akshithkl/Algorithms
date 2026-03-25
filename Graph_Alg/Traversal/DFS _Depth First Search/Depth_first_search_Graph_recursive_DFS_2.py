# DFS with recursion -O(V + E) where V is the number of nodes and E is the number of edges
from collections import defaultdict

def dfs_recursive(node):
    print(node)
    
    for nei_node in D[node]:
        if nei_node not in seen:
            seen.add(nei_node)
            dfs_recursive(nei_node)

source = 0    # node
seen  = set()
seen.add(source)

D = defaultdict(list)

n = 8 
A = [[0,1], [1, 2], [0, 3], [3, 4], [3, 6], [3, 7], [4, 2], [5, 2]]

for u, v in A:
    D[u].append(v)


print(dfs_recursive(source)) 
