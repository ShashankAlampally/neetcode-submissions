class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        final = nums[0]
        maxi = nums[0]
        mini = nums[0]


        for i in range(1,len(nums)):
            x = maxi*nums[i]
            y = mini*nums[i]
            maxi = max(nums[i],x,y)
            mini = min(nums[i],x,y)
            final = max(maxi,final)
        
        return final
