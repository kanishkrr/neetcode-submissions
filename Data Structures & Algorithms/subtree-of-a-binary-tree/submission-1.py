# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subroot: Optional[TreeNode]) -> bool:

        def sameTree(p, q):
            if not p and not q:
                return True
            elif not p or not q or p.val != q.val:
                return False
            else:
                return sameTree(p.left, q.left) and sameTree(p.right, q.right)

        def dfs(node, subnode):
            if node is None:
                return False

            if sameTree(node, subnode):
                return True

            return dfs(node.left, subnode) or dfs(node.right, subnode)

        return dfs(root, subroot)




