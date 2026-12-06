class Solution:
    def isPalindrome(self, s: str) -> bool:
        neu = ""
        
        for i in s:
            if(i.isalnum()):
                neu += i.lower()
        n = len(neu)
        if(n == 0):
            return True
        x = n - 1
        y = n//2 + 1
        for i in range(y):
            if(neu[x] != neu[i]):
                return False
            x -= 1
        
        return True