class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        obj = {}

        for index,value in enumerate(nums):
            find = target - value
            if(find in obj):
                if(index <= obj[find][0]):
                    return [index,obj[find][0]]
                else:
                    return [obj[find][0],index]
            if(value in obj):
                obj[value].append(index)
            else:
                obj[value] = [index]
        


        
        