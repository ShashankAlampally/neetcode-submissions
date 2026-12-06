class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        obj = {}
        final = []
        n = len(nums)
        for i in nums:
            if(i in obj):
                obj[i] += 1
            else:
                obj[i] = 1
        temp = [[] for i in range(n + 1)]
        for key,value in obj.items():

            temp[value].append(key)
            

        for i in range(n,0,-1):
            if(temp[i] == []):
                continue
            
            final.extend(temp[i])
            if(len(final) >= k):
                return final

        
