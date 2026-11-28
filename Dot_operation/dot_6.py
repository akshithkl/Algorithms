class WeightedNode:
    def __init__(self, node, weight):
        self.node = node
        self.weight = weight

class Graph:
    def __init__(self):
        self.adj = {}

    def add_edge(self, u, v, w):
        if u not in self.adj:
            self.adj[u] = []
        self.adj[u].append(WeightedNode(v, w))

g = Graph()
g.add_edge(0, 1, 4)
print(g.adj[0][0].node)    # 1
print(g.adj[0][0].weight)  # 4
