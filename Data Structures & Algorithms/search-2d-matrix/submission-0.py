class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        out = len(matrix)
        ins = len(matrix[0])
        mat = -1

        left = 0
        right = out - 1

        while(left <= right):
            mid = (left+right)//2
            temp = matrix[mid]
            if(target < temp[0]):
                right = mid - 1
            elif(target > temp[ins-1]):
                left = mid + 1
            else:
                mat = mid
                break
            
        lef = 0
        rig = ins - 1
        while(lef <= rig):
            mi = (lef + rig)//2
            val = matrix[mat][mi]
            if(target == val):
                return True
            elif(target < val):
                rig = mi - 1
            else:
                lef = mi + 1
        
        return False
            
