from typing import List

import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # make adjacency list
        graph={}
        for v1, v2, edgeCost in times:
            if  v1 not in graph:
                graph[v1]=[]
            graph[v1].append((v2, edgeCost))

            if v2 not in graph:
                graph[v2]=[]

        # Dijkstra
        minHeap=[(0, None, k)] # (TotalCost, Prev., CurrentNode)
        distances=[ float("inf") for _ in range(n+1)]
        while len(minHeap) > 0:
            currentNodeCost, prev,  currentNode = heapq.heappop(minHeap)
            if currentNodeCost >= distances[currentNode] :
                continue
    
            distances[currentNode]=currentNodeCost
            for neighbor, edgeCost in graph[currentNode]:
                if currentNodeCost + edgeCost >= distances[neighbor] :
                    continue
                heapq.heappush(minHeap, (currentNodeCost + edgeCost, currentNodeCost, neighbor))
        
        return -1 if any([  d==float("inf") for d in distances[1:]]) else max(distances[1:])
    