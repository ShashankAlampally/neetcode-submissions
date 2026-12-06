# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        x = deque([root])
        
        first = subRoot.val
        a = []

        while(x):
            temp = x.popleft()  

            if(temp is None):
                continue

            if(temp.val == first):
                a.append(temp)
            x.append(temp.left)
            x.append(temp.right)
        
        if(len(a) == 0):
            return False
        b = []
        for i in a:
            z = deque([i])
            y = deque([subRoot])
            while(z and y):
                u = z.popleft()
                v = y.popleft()

                if(u is None and v is None):
                    continue
                if((u is None and v is not None) or (u is not None and v is None) ):
                    b.append(False)
                    break
                if(u.val != v.val):
                    b.append(False)
                    break
            
                z.append(u.left)
                z.append(u.right)
                y.append(v.left)
                y.append(v.right)
        if(len(b) == len(a)):
            return False
        else:
            return True