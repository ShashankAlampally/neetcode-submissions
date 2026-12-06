# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        q = deque([root])
        stage = []
        if(q[0] is None):
            return []
        final = []
        temp = []
        while(q):
            x = q.popleft()
            temp.append(x.val)
            if(x.left is not None):

                stage.append(x.left)
            if(x.right is not None):
                stage.append(x.right)
            if(not q):
                final.append(temp)
                temp = []
                q = deque(stage)
                stage = []
        last =[]
        for i in final:
            last.append(i[-1])
        
        return last