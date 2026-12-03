# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        d = {val: i for i, val in enumerate(inorder)}
        idx = 0

        def dfs(l, r):
            nonlocal idx
            if l > r:
                return None

            val = preorder[idx]
            idx+=1
            node = TreeNode(val)

            mid = d[val]
            node.left = dfs(l, mid-1)
            node.right = dfs(mid+1, r)
            return node

        return dfs(0, len(inorder)-1)
        