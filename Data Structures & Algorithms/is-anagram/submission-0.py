class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)
        if(n != m):
            return False
        objS = {}
        objT = {}
        for i in range(n):
            if(s[i] in objS):
                objS[s[i]] += 1
            else:
                objS[s[i]] = 1
            
            if(t[i] in objT):
                objT[t[i]] += 1
            else:
                objT[t[i]] = 1
        if(objS == objT):
            return True
        else:
            return False
            
        