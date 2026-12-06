class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        obj = {}

        for i in nums:
            if(i in obj):
                continue
            obj[i] = 1
        
        maxi = 0

        for i,value in obj.items():
            if(obj[i] == 0):
                continue
            bef = i - 1
            aft = i + 1
            temp = 1
            while(aft in obj):
                temp += 1
                obj[aft] = 0
                aft += 1
                
            
            while(bef in obj):
                temp += 1
                obj[bef] = 0
                bef -= 1
            maxi = max(maxi,temp)
        
        return maxi

