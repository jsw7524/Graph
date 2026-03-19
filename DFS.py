import AdjacencyList   

def DFS(graph, start, visited=None):
    if visited is None:
        visited = set()
    
    visited.add(start)
    print(start)  # Process the vertex (e.g., print it)

    for neighbor in graph.get_neighbors(start):
        if neighbor not in visited:
            DFS(graph, neighbor, visited)

# Example usage:
if __name__ == "__main__":
    graph = AdjacencyList.AdjancencyList()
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

    print("DFS starting from vertex 0:")
    DFS(graph, 0)  # Output will show the order of vertices visited in DFS

    print("DFS starting from vertex 3:")
    DFS(graph, 3)  # Output will show the order of vertices visited in DFS
