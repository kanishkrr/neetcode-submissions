# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        num = 0
        count = 0

        def dfs(node):
            nonlocal count, num
            if not node:
                return
            
            if node.left and count < k:
                dfs(node.left)

            if count < k:
                num = node.val
                count += 1
            
            if node.right and count < k:
                dfs(node.right)
    
        dfs(root)
        return num