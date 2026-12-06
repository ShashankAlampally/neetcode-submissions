# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        q = deque([root])

        while(q):
            temp = q.popleft()
            if(temp is not None):

                left = temp.left
            
                right = temp.right

                temp.left = right
                temp.right = left
                q.append(temp.left)
                q.append(temp.right)

            
        return root