class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        final = ""
        x = [[0] * n for _ in range(n)]
        
        for i in range(n):
            x[i][i] = 1
        

        final = s[0]
        i = 0
        j = 1
        while(j < n):
            if(s[i] == s[j]):
                x[i][j] = 1
                if(len(final) < j + 1 - i):
                    final = s[i:j+1]
            else:
                x[i][j] = 0
            i += 1
            j += 1
        
        for a in range(2,n):
            i = 0
            j = a
            while(j < n):
                if(s[i] == s[j] and x[i+1][j-1] == 1):
                    x[i][j] = 1
                    if(len(final) < j + 1 - i):
                        final = s[i:j+1]
                else:
                    x[i][j] = 0
                i += 1
                j += 1
        
        return final
        
        