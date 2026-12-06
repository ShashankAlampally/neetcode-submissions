class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        obj = {}

        for index,value in enumerate(nums):
            find = target - value
            if(find in obj):
                if(index <= obj[find]):
                    return [index,obj[find]]
                else:
                    return [obj[find],index]
            if(value in obj):
                continue
            else:
                obj[value] = index
        


        
        