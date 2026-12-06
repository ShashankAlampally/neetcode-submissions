class Solution:
    def isValid(self, s: str) -> bool:

        obj = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }
        n = len(s)
        cur = ""

        i = 0
        while(i<n):
            if(s[i] in obj):
                if(cur):
                    if(cur[-1] == obj[s[i]]):
                        cur = cur[:-1]
                    else:
                        return False
                else:
                    return False
            else:
                cur += s[i]
            i += 1
        
        if(cur):
            return False
        else:
            return True