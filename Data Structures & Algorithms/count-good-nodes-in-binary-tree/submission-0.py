# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0

        def Traverse(base,h):
            nonlocal count
            if(base is None):
                return

            
            
            if(base.val >= h):
                count += 1
            
            current = max(base.val,h)

            Traverse(base.left,current)
            Traverse(base.right,current)
        
        Traverse(root,root.val)
        return count