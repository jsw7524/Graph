#You are given an m x n grid where each cell can have one of three values:
#     0 representing an empty cell,
#     1 representing a fresh orange, or
#     2 representing a rotten orange.
# Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes rotten.
# Return the minimum number of minutes that must elapse until no cell has a fresh orange. If this is impossible, return -1.

from typing import List

class Solution:

    def __init__(self):
        self.height=0
        self.width=0
        self.rottens=[]

    def getOrangesLocation(self, grid, status):
        result=[]
        for y in range(self.height):
            for x in range(self.width):
                if grid[y][x] == status:
                    result.append((y,x))
        return result
    
    def simulate(self, grid, queue):
        directions=[(1,0),(-1,0),(0,1),(0,-1)]
        nextTime=[]
        while len(queue) > 0:
            ry, rx = queue.pop(0)
            for offsetY, offsetX in directions:
                if ry+offsetY >= 0 and ry+offsetY < self.height and rx+offsetX >= 0 and rx+offsetX < self.width:
                    if grid[ry+offsetY][rx+offsetX] == 1:
                        grid[ry+offsetY][rx+offsetX] = 2
                        nextTime.append((ry+offsetY, rx+offsetX))
        return nextTime

    def orangesRotting(self, grid: List[List[int]]) -> int:
        self.height=len(grid)
        self.width=len(grid[0])

        self.rottens=self.getOrangesLocation(grid, 2)
        minute=0
        queue=self.rottens

        while True:
            queue = self.simulate(grid, queue)
            if len(queue) == 0:
                break 
            minute+=1

        return  minute if 0==len(self.getOrangesLocation(grid, 1)) else -1
    

sln=Solution()
assert 4==sln.orangesRotting([[2,1,1],[1,1,0],[0,1,1]])
assert -1==sln.orangesRotting([[2,1,1],[0,1,1],[1,0,1]])
assert 0==sln.orangesRotting([[0,2]])

