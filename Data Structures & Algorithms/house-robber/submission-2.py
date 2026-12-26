class Solution:
    def rob(self, nums: List[int]) -> int:
        if(len(nums) == 1 ):
            return nums[0]
        obj = {
            0 : nums[0],
            1 : max(nums[0],nums[1])
        }

        def rec(n):

            if(n in obj):
                return obj[n]

            
            obj[n] = max(
                rec(n-2) + nums[n],rec(n-1)
            )

            return obj[n]
        

        return rec(len(nums)-1)