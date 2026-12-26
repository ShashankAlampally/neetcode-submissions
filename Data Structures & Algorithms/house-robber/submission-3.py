class Solution:
    def rob(self, nums: List[int]) -> int:
        if(len(nums) == 1 ):
            return nums[0]
        prev1 = nums[0]
        prev2 = max(nums[0],nums[1])
        n = len(nums)
        i = 2
        maxi = max(nums[0],nums[1])
        while(i < n):
            maxi = max(prev1 + nums[i],prev2)
            prev1 = prev2
            prev2 = maxi
            i += 1
        
        return maxi
