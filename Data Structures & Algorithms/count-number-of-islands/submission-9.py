from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        dir = [(1,0),(-1,0),(0,1),(0,-1)]
        #dont want this to be a memory test so gonna write out my thoguhts

        #want to dfs look at every deeper layer and level
        #tldr find node mark it as visited, check its neighbors add them to a q and keep going until that q is exhausted, count that as one island and then repeat
        #i dont actually know the bfs or if its necessary here so might be worthwhile
        #basically want to loop over On where n is r*c
        rowslen = len(grid)
        colslen = len(grid[0])
        islands = 0
        #q = deque()
        def dfs(r,c):
            grid[r][c] = "0" #mark as visited does this double mark?
            #q.append((r,c)) #append as tuple to q
            #process
            for dr,dc in dir:
                nr = r + dr
                nc = c + dc
                if(nr>=0 and nr<rowslen and nc>=0 and nc<colslen and grid[nr][nc]=="1"): #short circuit
                    #q.append((r,c)) #append to q
                    dfs(nr, nc)

        for r in range(rowslen): #dang same misatks as last time no range
            for c in range(colslen):
                if grid[r][c] == "1": #mark as visited and start dfs
                    #grid[r][c] = "0" #i remember form yday u telling me that theres a case where u cant modify the grid in that case woudl u use a hashmap or osemthing?
                    dfs(r, c)
                    islands +=1
        return islands
                
                

        
