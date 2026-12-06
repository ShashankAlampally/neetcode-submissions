class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = 0
        ind = -1
        prod = 1
        length = len(nums)
        final = []
        for index,i in enumerate(nums):
            if(i == 0):
                n += 1
                ind = index
                if(n == 2):
                    return [0]*length
                continue
            prod *= i

        if(n == 1):
            temp = [0]*length
            temp[ind] = prod
            return temp
        
        for i in nums:
            val = prod//i
            final.append(val)

        return final