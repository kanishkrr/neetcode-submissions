"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        #the goal of the problem is to return a cloned graph
        #run DFS from the start node, while simultaneously keeping an oldToNew dict that stores the old node as key, and new node is the value
        #as you traverse through it, if a node is already in the dict, just return its copy
        #if a node is not in the dict, create its copy + store in the dict, then traverse its neighbors via dfs
        #use dfs to store the copies of the neighbors
        #return the copy of the root node

        if node is None:
            return None

        old_to_new = {}

        def dfs(n):
            if n in old_to_new:
                return old_to_new[n]

            if n not in old_to_new:
                copy = Node(n.val)
                old_to_new[n] = copy

                for neighbor in n.neighbors:
                    old_to_new[n].neighbors.append(dfs(neighbor))

                return copy
        
        dfs(node)

        return old_to_new[node]


