# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        flag = True
        def Traverse(base):
            nonlocal flag
            if(base is None):
                return 0

            left = Traverse(base.left)
            right = Traverse(base.right)
            if(abs(left - right)> 1):
                flag = False
            return max(left,right) + 1
        Traverse(root)
        return flag