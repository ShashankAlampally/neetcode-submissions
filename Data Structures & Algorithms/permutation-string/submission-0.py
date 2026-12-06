class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        size = len(s1)
        obj1 = {}

        for i in s1:
            if(i in obj1):
                obj1[i] += 1
            else:
                obj1[i] = 1
        
        tempObj = {}
        n = 0
        
        for index,i in enumerate(s2):
            
            if(i not in obj1):
                tempObj = {}
                n = 0
                continue
            
            if(n<size):

                if(i in tempObj):
                    tempObj[i] += 1
                else:
                    tempObj[i] = 1
                n += 1
                if(size == n):
                    if(tempObj == obj1):
                        return True
            elif(n == size):
                first = s2[index - size]
                temp = tempObj[first]
                if(temp == 1):
                    tempObj.pop(first)
                else:
                    tempObj[first] -= 1
                
                if(i in tempObj):
                    tempObj[i] += 1
                else:
                    tempObj[i] = 1
                
                if(tempObj == obj1):
                    return True
        return False



