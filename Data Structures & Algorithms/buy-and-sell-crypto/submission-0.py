class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        left = 0
        right = 1
        maxi = 0
        while(left < n and right < n):
            if(prices[left] >= prices[right]):
                left = right
                right = right + 1
            else:
                temp = prices[right] - prices[left]
                maxi = max(maxi,temp)
                right += 1
            
                
        
        return maxi