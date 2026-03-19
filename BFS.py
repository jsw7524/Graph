import AdjacencyList   

def BFS(graph, start):
    visited = set()
    queue = [start]
    
    while queue:
        vertex = queue.pop(0)
        if vertex not in visited:
            visited.add(vertex)
            print(vertex)  # Process the vertex (e.g., print it)

            for neighbor in graph.get_neighbors(vertex):
                if neighbor not in visited:
                    queue.append(neighbor)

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

    print("BFS starting from vertex 0:")
    BFS(graph, 0)  # Output will show the order of vertices visited in DFS

    print("BFS starting from vertex 3:")
    BFS(graph, 3)  # Output will show the order of vertices visited in DFS
