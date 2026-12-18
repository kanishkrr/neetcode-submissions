# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        best = 0
        def dfs(node):
            nonlocal best
            if node is None:
                return 0

            left = dfs(node.left)
            right = dfs(node.right)
            best = max(best, left+right)
            
            return max(dfs(node.left), dfs(node.right))+1

        dfs(root)
        return best

        

