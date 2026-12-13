class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        i = 0
        
        n = len(nums)
        final = []
        while(i<n):
            t = len(final)
            if(t<k):
                heapq.heappush(final,nums[i])
            else:
                if(nums[i] > final[0]):
                    heapq.heapreplace(final, nums[i])
            i += 1
        
        return final[0]