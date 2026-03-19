class AdjancencyList:
    def __init__(self):
        self.adjacency_list = {}

    def add_vertex(self, vertex):
        if vertex not in self.adjacency_list:
            self.adjacency_list[vertex] = []

    def add_edge(self, vertex1, vertex2):
        if vertex1 in self.adjacency_list and vertex2 in self.adjacency_list:
            self.adjacency_list[vertex1].append(vertex2)
            self.adjacency_list[vertex2].append(vertex1)

    def get_neighbors(self, vertex):
        return self.adjacency_list.get(vertex, [])

    def __str__(self):
        return str(self.adjacency_list) 
    
# Example usage:
if __name__ == "__main__":
    graph = AdjancencyList()
    graph.add_vertex(0)
    graph.add_vertex(1)
    graph.add_vertex(2)
    graph.add_vertex(3)
    graph.add_vertex(4)

    graph.add_edge(0, 1)
    graph.add_edge(0, 4)
    
    graph.add_edge(1, 2)      
    graph.add_edge(1, 3)    
    graph.add_edge(1, 4)

    graph.add_edge(2, 3)   
    graph.add_edge(3, 4)   

    print(graph)  # Output: {0: [1, 4], 1: [0, 4, 3], 2: [3], 3: [1, 2, 4], 4: [0, 1, 3]}
    print(graph.get_neighbors(1))  # Output: [0, 4, 3]