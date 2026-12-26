class Solution:
    def climbStairs(self, n: int) -> int:
        
        obj = {
            0 : 1,
            1 : 1
        }


        def rec(k):
            
            if(k in obj):
                return obj[k]
            
            i = rec(k-1)
            obj[k-1] = i
            j = rec(k-2)
            obj[k-2] = j
            
            return i + j 

        return rec(n)