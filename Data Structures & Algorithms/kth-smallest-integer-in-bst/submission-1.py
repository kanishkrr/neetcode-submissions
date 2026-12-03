# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        values = []
        tracker = 0

        def dfs(node):

            nonlocal values, tracker

            if tracker == k:
                return

            if node.left:
                dfs(node.left)

            values.append(node.val)
            tracker += 1

            if node.right:
                dfs(node.right)

        dfs(root)

        return values[k-1]

            
            

            

        