class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        r = len(grid)
        c = len(grid[0])
        final = 0
        def cover(x,y,count):
            nonlocal final
            if(x > 0 and grid[x-1][y] == 1):
                grid[x-1][y] = -1
                count = cover(x-1,y,count + 1)
            
            if(x < r - 1 and grid[x+1][y] == 1):
                grid[x+1][y] = -1
                count = cover(x+1,y,count + 1)
            
            if(y > 0 and grid[x][y-1] == 1):
                grid[x][y-1] = -1
                count = cover(x,y-1,count + 1)
            
            if(y < c-1 and grid[x][y+1] == 1):
                grid[x][y+1] = -1
                count = cover(x,y+1,count + 1)
            
            return count
        
        for i in range(r):
            for j in range(c):
                if(grid[i][j] == 1):
                    grid[i][j] = -1
                    temp = cover(i,j,1)
                    final = max(temp,final)
        return final