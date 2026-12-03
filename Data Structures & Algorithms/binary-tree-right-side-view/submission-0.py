# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        q = deque([root])
        ans = []

        while q:
            
            size = len(q)
            temp = []

            for _ in range(size):
                node = q.popleft()

                if node is None:
                    continue

                temp.append(node.val)

                if node.left:q.append(node.left)
                if node.right:q.append(node.right)
            
            if temp:
                ans.append(temp[-1])

        return ans
                

            




            

            
        