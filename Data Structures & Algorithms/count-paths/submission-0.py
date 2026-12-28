class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        if(m == 1 and n == 1):
            return 1
        obj = {
            (0,0) : 0,
            (1,0) : 1,
            (0,1) : 1
        }

        di = [(-1,0),(0,-1)]
        
        def rec(x,y):
            if((x,y) in obj):
                return obj[(x,y)]
            
            total = 0
            for i in di:
                a , b = x + i[0],y + i[1]
                if(0 <= a < m  and 0 <= b < n ):

                    temp = rec(a,b)
                    obj[(a,b)] = temp
                    total += temp
            
            return total
        
        return rec(m-1,n-1)
