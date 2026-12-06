class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        final = {}
        a = []
        for i in strs:
            temp = [0]*26
            for j in i:
                x = ord(j) - ord('a')
                temp[x] += 1
            z = tuple(temp)
            if(z in final):
                final[z].append(i)
            else:
                final[z] = [i]
        
        for key,value in final.items():
            a.append(value)
        
        return a