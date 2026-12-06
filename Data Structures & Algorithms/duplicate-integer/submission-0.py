class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # sortedNums = nums.sort()
        obj = {}

        for i in nums:
            if(i in obj):
                return True
            obj[i] = 1
        
        return False

