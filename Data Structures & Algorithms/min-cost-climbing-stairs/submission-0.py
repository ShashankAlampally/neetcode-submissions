class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        obj = {
            0 : 0,
            1 : 0
        }

        def rec(n):

            if(n in obj):
                return obj[n]
            

            i = rec(n-1)
            obj[n-1] = i
            j = rec(n-2)
            obj[n-2] = j

            return min(i + cost[n-1],j + cost[n-2]) 
        
        x = rec(len(cost))
        print(obj)
        return x