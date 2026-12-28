class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        x = [[0]*n for _ in range(n)]
        
        final = 0

        for i in range(n):
            x[i][i] = 1
            final += 1

            if(i + 1 < n):
                if(s[i] == s[i+1]):
                    x[i][i+1] = 1
                    final += 1
        
        
        for a in range(2,n):
            i = 0
            j = a

            while(j < n):
                if(s[i] == s[j] and x[i+1][j-1] == 1):
                    x[i][j] = 1
                    final += 1
                i += 1
                j += 1
        
        return final