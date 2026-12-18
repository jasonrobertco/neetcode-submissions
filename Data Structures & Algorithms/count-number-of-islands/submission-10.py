from collections import deque
class Solution:

    def numIslands(self, grid: List[List[str]]) -> int:
        dir = [(1,0),(-1,0),(0,1),(0,-1)]
        q = deque()
        def bfs(): #check neighbors add to a q
            while q:
                r, c = q.popleft()
                for dr, dc in dir:
                    nr = dr + r
                    nc = dc + c
                    if (nr>=0 and nr<rowslen and nc>=0 and nc<colslen and grid[nr][nc] == "1"):
                        grid[nr][nc] = "0"
                        q.append((nr,nc))

                    
        island = 0
        #if a node is 1 then bfs
        rowslen, colslen = len(grid), len(grid[0])
        for r in range(rowslen):
            for c in range(colslen):
                if grid[r][c] == "1":
                    grid[r][c] = "0" #mark visited
                    q.append((r, c)) #append to q
                    bfs()
                    island += 1
        return island

