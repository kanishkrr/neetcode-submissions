# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        

        def dfs(node, max_so_far):

            if node is None:
                return 0

            count=0
            max_val = max_so_far

            if node.val>=max_so_far:
                count=1
                max_val=node.val
            
            left = dfs(node.left, max_val)
            right = dfs(node.right, max_val)

            return left+right+count
        
        return dfs(root, root.val)


