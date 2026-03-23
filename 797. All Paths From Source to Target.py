from typing import List


class Solution:

    def DFS(self, start):
    
        if self.target == start:
            self.result.append([n for n in self.path])

        else:
            for neighbor in self.graph[start]:
                if neighbor not in self.visited:
                    self.path.append(neighbor)
                    self.visited.add(neighbor)
                    self.DFS(neighbor)
                    self.visited.remove(neighbor)
                    self.path.pop(-1)


    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        self.result=[]
        self.graph=graph
        self.visited = set()
        self.target = len(graph)-1
        self.path=[0]
        self.DFS(0)
        return self.result


        