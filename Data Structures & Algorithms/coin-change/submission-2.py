class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        final = 0
        coins.sort(reverse=True)
        if(amount == 0):
            return 0
        q = deque([(amount,0)])
        obj = {

        }
        while(q):
            curr,count = q.popleft()
            
            for i in coins:
                p = count +1
                r = curr - i
                if(r not in obj):
                    if(r == 0):
                        return p 
                    if(r > 0):
                        q.append((r,p))
                        obj[r] = 1
            
        return -1