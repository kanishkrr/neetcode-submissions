# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subroot: Optional[TreeNode]) -> bool:
 
        if not subroot and root: #subroot empty, root exist
            return True
        elif not root and subroot: #root exist, subroot empty
            return False
        elif not root and not subroot:
            return True
        else:
            if self.isSameTree(root, subroot):
                return True
            else:
                return self.isSubtree(root.left, subroot) or self.isSubtree(root.right, subroot)

            # if the values of the roots are equal to each other, run is same tree

            # if not run recursive isSubtree on the two children + subtree

    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        if not p and not q:
            return True
        elif p and q:
            if p.val == q.val:
                return self.isSameTree(p.right, q.right) and self.isSameTree(p.left, q.left)
            return False
        else:
            return False


        