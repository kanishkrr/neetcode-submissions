# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(node):
            if not node: return [True, 0]

            balanced = True

            left = dfs(node.left)
            right = dfs(node.right)
            difference = abs(left[1]-right[1])

            if (not left[0] or not right[0]) or difference>1:
                balanced = False

            return [balanced, max(left[1], right[1])+1]

        return dfs(root)[0]
        