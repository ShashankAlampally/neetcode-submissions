class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        r = len(grid)
        c = len(grid[0])
        final = 0
        def cover(x,y):

            if(x > 0 and grid[x-1][y] == "1"):
                grid[x-1][y] = "#"
                cover(x-1,y)
            
            if(x < r - 1 and grid[x+1][y] == "1"):
                grid[x+1][y] = "#"
                cover(x+1,y)
            
            if(y > 0 and grid[x][y-1] == "1"):
                grid[x][y-1] = "#"
                cover(x,y-1)
            
            if(y < c-1 and grid[x][y+1] == "1"):
                grid[x][y+1] = "#"
                cover(x,y+1)

            return
        
        for i in range(r):
            for j in range(c):
                if(grid[i][j] == "1"):
                    final += 1
                    cover(i,j)

        return final