class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        wordDict.sort(key=len,reverse=True)
        q = deque(wordDict)

        print(wordDict[0])
        
        obj = {

        }

        while(q):
            temp = q.popleft()
            if(temp == s):
                return True
            for i in wordDict:
                x = temp + i
                if(x == s):
                    return True
                if(len(x) <= len(s) and x not in obj and x == s[:len(x)]):

                    q.append(x)
                    obj[x] = 1
        return False
        
