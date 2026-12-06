class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        left = 0
        right = n - 1

        while(left <= right):
            if(left == right):
                return nums[left]
            mid = (left+right)//2
            val = nums[mid]
            if(val > nums[right]):
                left = mid + 1
            elif(nums[left] > val):
                if(val > nums[mid - 1]):
                    right = mid - 1
                else:
                    return val
            elif(nums[left] <= val):
                return nums[left]