# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        maxi = 0

        def Traverse(base):
            nonlocal maxi
            if(base is None):
                return 0
            
            left = Traverse(base.left)
            right = Traverse(base.right)
            maxi = max(left + right,maxi)
            return max(left , right) + 1
        
        Traverse(root)
        return maxi