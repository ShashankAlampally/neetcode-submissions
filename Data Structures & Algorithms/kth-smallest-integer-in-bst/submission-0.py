# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        answer = None
        def Traverse(base):
            nonlocal count,answer

            if(base is None or answer is not None):
                return

            Traverse(base.left)
            count += 1
            if(count == k):
                answer = base.val
                return
            Traverse(base.right)
        
        Traverse(root)
        return answer