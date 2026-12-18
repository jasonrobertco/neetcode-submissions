from collections import deque #had to look this up
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #tldr every time i see a 1 i want to bfs and add it to a q
        dir = [(-1,0), (1,0), (0,-1), (0, 1)]
        #check every dir

        #im not sure if i need a separate funciton trying
        rows = len(grid)
        cols = len(grid[0])

        islands = 0
        
        q = deque() #had to look this up

        #need to hit every el once
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    grid[r][c] = "0"
                    #im getitng ocnfused on how to mark as visited will best attempt
                    #look in all dir and add to a q?
                    q.append((r,c)) #append a tuple
                    while q:
                        qr, qc = q.pop()
                        for dr, dc in dir: #check bounds to right
                            nr = qr + dr
                            nc = qc + dc
                            if nr>=0 and nr<rows and nc>=0 and nc<cols and grid[nr][nc] == "1":
                                #mark as visited add to q
                                grid[nr][nc] = "0"
                                q.append((nr, nc)) 
                    islands += 1



        return islands

                    