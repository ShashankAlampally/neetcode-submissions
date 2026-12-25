class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        good = 0
        bad = 0
        q = deque()
        r = len(grid)
        c = len(grid[0])
        for i in range(r):
            for j in range(c):
                if(grid[i][j] == 2):
                    q.append((i,j))
                    bad += 1
                elif(grid[i][j] == 1):
                    good += 1
        
        
        
        if(good == 0):
            return 0
        if(bad == 0):
            return -1
        
        maxi = 0
        
        p = bad
        while(q and good > 0):
            maxi += 1
            k = 0
            for i in range(p):

                x,y = q.popleft()
            
                if(x > 0 and grid[x-1][y] == 1):
                    good -= 1
                    grid[x-1][y] = 2
                    q.append((x-1,y))
                    k += 1
                if(x < r - 1 and grid[x+1][y] == 1):
                    good -= 1
                    grid[x+1][y] = 2
                    q.append((x+1,y))
                    k += 1
                if(y > 0 and grid[x][y-1] == 1):
                    good -= 1
                    grid[x][y-1] = 2
                    q.append((x,y-1))
                    k += 1
                if(y < c - 1 and grid[x][y+1] == 1):
                    good -= 1
                    grid[x][y+1] = 2
                    q.append((x,y+1))
                    k += 1
            p = k
        
        if(good == 0):
            return maxi
        else:
            return -1