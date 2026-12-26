class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        obj = {
            0 : 0,
            1 : 0
        }

        def rec(n):

            if(n in obj):
                return obj[n]
            

            obj[n] = min(
                rec(n-1) + cost[n-1],
                rec(n-2) + cost[n-2]
            )

            return obj[n] 
        
        return rec(len(cost))