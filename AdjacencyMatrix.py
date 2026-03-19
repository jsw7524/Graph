# Adjacency Matrix representation of a graph
class AdjacencyMatrix:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = [[0 for _ in range(vertices)] for _ in range(vertices)]

    def add_edge(self, u, v):
        self.graph[u][v] = 1
        self.graph[v][u] = 1  # For undirected graph

    def print_graph(self):
        for row in self.graph:
            print(row)

# Example usage
if __name__ == "__main__":
    g = AdjacencyMatrix(5)
    g.add_edge(0, 1)
    g.add_edge(0, 4)
    g.add_edge(1, 4)
    g.add_edge(1, 2)    
    g.add_edge(1, 3)
    g.add_edge(2, 3)
    g.add_edge(3, 4)
    g.print_graph()
