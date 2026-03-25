from collections import defaultdict

class Graph:
    def __init__(self, vertices):
        self.V = vertices  # Number of vertices
        self.graph = defaultdict(list)  # Adjacency list representation of the graph
        self.index = [-1] * self.V  # Stores the index of each node
        self.low_link = [-1] * self.V  # Stores the lowest index reachable from each node
        self.on_stack = [False] * self.V  # Tracks whether a node is on the stack
        self.stack = []  # Stack to store the nodes of the current DFS path
        self.sccs = []  # List to store the strongly connected components

    def add_edge(self, u, v):
        self.graph[u].append(v)

    # Helper function for DFS
    def dfs(self, v):
        self.index[v] = self.low_link[v] = self.index_counter
        self.index_counter += 1
        self.stack.append(v)
        self.on_stack[v] = True
        
        # Recur for all the vertices adjacent to v
        for neighbor in self.graph[v]:
            if self.index[neighbor] == -1:  # If neighbor is not visited
                self.dfs(neighbor)
                self.low_link[v] = min(self.low_link[v], self.low_link[neighbor])
            elif self.on_stack[neighbor]:  # If neighbor is in the stack (part of the current DFS path)
                self.low_link[v] = min(self.low_link[v], self.index[neighbor])
        
        # If v is a root node, pop all nodes in the current SCC
        if self.low_link[v] == self.index[v]:
            scc = []
            while True:
                node = self.stack.pop()
                self.on_stack[node] = False
                scc.append(node)
                if node == v:
                    break
            self.sccs.append(scc)

    # Function to perform Tarjan's algorithm
    def tarjan(self):
        self.index_counter = 0  # Counter for assigning indices to nodes
        for i in range(self.V):
            if self.index[i] == -1:  # If node i is not visited
                self.dfs(i)
        return self.sccs

# Example usage of Tarjan's algorithm
g = Graph(5)
g.add_edge(0, 1)
g.add_edge(1, 2)
g.add_edge(2, 0)
g.add_edge(1, 3)
g.add_edge(3, 4)

sccs = g.tarjan()
print("Strongly Connected Components:")
for scc in sccs:
    print(scc)



# Time Complexity: O(V + E)

# V is the number of vertices, and E is the number of edges. Tarjan’s algorithm performs a DFS on each vertex and edge at most once.

# Space Complexity: O(V + E)

# Space is used for storing the graph, the DFS stack, and auxiliary arrays (index, low_link, on_stack).