class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)
        if(n != m):
            return False
        obj = {}

        for i in range(n):
            if(s[i] in obj):
                obj[s[i]] += 1
            else:
                obj[s[i]] = 1
        
        for i in range(n):
            if(t[i] in obj):
                obj[t[i]] -= 1
        
        for key,value in obj.items():
            if(value != 0):
                return False

        return True
            
        