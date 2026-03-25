from collections import defaultdict

class Graph:
    def __init__(self, vertices):
        self.V = vertices        # Number of vertices
        self.graph = defaultdict(list)  # Adjacency list representation of the graph

    def add_edge(self, u, v):
        self.graph[u].append(v)

    # Helper function for DFS
    def dfs(self, v, visited, stack):
        visited[v] = True
        # Recur for all the vertices adjacent to this vertex
        for neighbor in self.graph[v]:
            if not visited[neighbor]:
                self.dfs(neighbor, visited, stack)
        # Push the vertex to stack after all adjacent vertices are visited
        stack.append(v)

    # Function to reverse the graph
    def reverse_graph(self):
        reversed_graph = Graph(self.V)
        # Reverse all edges in the graph
        for u in range(self.V):
            for v in self.graph[u]:
                reversed_graph.add_edge(v, u)
        return reversed_graph

    # Function to perform Kosaraju's algorithm
    def kosaraju(self):
        stack = []
        visited = [False] * self.V
        
        # First DFS: Fill vertices in stack according to their finishing times
        for i in range(self.V):
            if not visited[i]:
                self.dfs(i, visited, stack)
        
        # Reverse the graph
        reversed_graph = self.reverse_graph()

        # Second DFS: Process all vertices in the order defined by stack
        visited = [False] * self.V
        sccs = []

        while stack:
            v = stack.pop()
            if not visited[v]:
                # Collect the SCC starting from vertex v
                scc_stack = []
                reversed_graph.dfs(v, visited, scc_stack)
                sccs.append(scc_stack)

        return sccs

# Example usage of Kosaraju's algorithm
g = Graph(5)
g.add_edge(0, 1)
g.add_edge(1, 2)
g.add_edge(2, 0)
g.add_edge(1, 3)
g.add_edge(3, 4)

sccs = g.kosaraju()
print("Strongly Connected Components:")
for scc in sccs:
    print(scc)



# Time Complexity: O(V + E)

# Two DFS traversals of the graph (each taking O(V + E) time).

# Reversing the graph also takes O(V + E) time.

# Space Complexity: O(V + E)

# Space is used for storing the graph, the reversed graph, and auxiliary data structures like the visited list and the stack.