# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        trace = []
        def Traverse(base):

            if(base is None):
                return False

            if(base == p):
                trace.append(base)
                return True
            x = Traverse(base.left)
            if(x):
                trace.append(base)
                return True
            y = Traverse(base.right)
            if(y):
                trace.append(base)
                return True
        Traverse(root)
        trace2 = []
        def Traverse2(base):

            if(base is None):
                return False

            if(base == q):
                trace2.append(base)
                return True
            x = Traverse2(base.left)
            if(x):
                trace2.append(base)
                return True
            y = Traverse2(base.right)
            if(y):
                trace2.append(base)
                return True
        
        Traverse2(root)
        f = set(trace2)
        for i in trace:
            if(i in f):
                return i