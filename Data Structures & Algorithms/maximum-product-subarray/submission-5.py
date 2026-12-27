class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        final = nums[0]
        def dp(n,maxi,mini):
            nonlocal final

            
            if(n + 1 == len(nums)):

                return
            
            x = maxi*nums[n+1]
            y = mini*nums[n+1]
            maxi = max(x,nums[n+1],y)
            mini = min(x,nums[n+1],y)
            final = max(maxi,final)


            dp(n+1,maxi,mini)
            
        dp(0,final,final)
        return final
