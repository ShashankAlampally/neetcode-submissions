# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def Traverse(base,maxi,mini):

            if(base is None):
                return True
            
            if(mini >= base.val or maxi <= base.val):
                return False
            
            left = Traverse(base.left,base.val,mini)
            if(not left):
                return False
            right = Traverse(base.right,maxi,base.val)
            if(not right):
                return False
            return True
            
        final = Traverse(root,float('inf') ,float('-inf'))
        return final