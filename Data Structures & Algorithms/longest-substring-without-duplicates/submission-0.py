class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        curObj = {}
        least = len(s)
        maxi = 0
        for index,value in enumerate(s):
            if(value in curObj):
                ind = curObj[value]
                for i in range(least,ind+1):
                    temp = s[i]
                    curObj.pop(temp)
                least = ind+1
            curObj[value] = index
            least = min(least,index)
            maxi = max(maxi,len(curObj))
        
        return maxi


