class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        final = [1]*len(nums)

        maxi = 1
        for i in range(len(nums)):

            for j in range(i):

                if(nums[i] > nums[j]):
                    final[i] = max(final[j] + 1,final[i])

                    maxi = max(maxi,final[i])
        

        return maxi
