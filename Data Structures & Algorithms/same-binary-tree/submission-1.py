# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        x = deque([p])
        y = deque([q])

        while(x and y):
            u = x.popleft()
            v = y.popleft()
            if(u is None and v is None):
                continue
            if u is None and v is not None:
                return False

            if u is not None and v is None:
                return False
            if(u.val != v.val):
                return False
            
            x.append(u.left)
            x.append(u.right)
            y.append(v.left)
            y.append(v.right)
        
        return True