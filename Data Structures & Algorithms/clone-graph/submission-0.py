"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        #goal: return a copy

        old_to_new = {}

        if node is None:
            return None

        def dfs(n):

            if n not in old_to_new:
                copy = Node(n.val)
                old_to_new[n] = copy

                for neighbor in n.neighbors:
                    copy.neighbors.append(dfs(neighbor))

            return old_to_new[n]


        dfs(node)

        return old_to_new[node]



        