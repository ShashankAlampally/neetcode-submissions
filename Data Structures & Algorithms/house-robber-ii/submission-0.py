class Solution:
    def rob(self, nums: List[int]) -> int:
        

        n = len(nums)

        if(n == 1):
            return nums[0]
        

        prev1 = nums[0]
        prev2 = max(nums[0],nums[1])
        if(n == 2):
            return prev2
        max1 = prev2

        i = 2

        while( i < n - 1):
            max1 = max(prev1 + nums[i],prev2)
            prev1 = prev2
            prev2 = max1
            i += 1
        

        prev1 = nums[1]
        prev2 = max(nums[1],nums[2])

        max2 = prev2

        i = 3

        while( i < n ):
            max2 = max(prev1 + nums[i],prev2)
            prev1 = prev2
            prev2 = max2
            i += 1


        return max(max1,max2)
