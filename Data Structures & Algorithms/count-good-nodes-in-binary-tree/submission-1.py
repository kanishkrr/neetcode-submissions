# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(node, maxSeen):
            if not node:
                return 0
            counter = 0
            m = maxSeen
            if node.val>=maxSeen:
                counter = 1
                m = node.val

            return dfs(node.left, m)+dfs(node.right, m)+counter
            
        return dfs(root, float('-inf'))