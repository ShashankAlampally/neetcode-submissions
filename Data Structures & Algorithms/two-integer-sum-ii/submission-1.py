class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        obj = {}

        for index,value in enumerate(numbers):
            find = target - value
            if(find in obj):
                if(index <= obj[find]):
                    return [index+1,obj[find]+1]
                else:
                    return [obj[find]+1,index+1]
            if(value in obj):
                continue
            else:
                obj[value] = index
        
