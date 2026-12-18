"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        old_to_new = {}
        curr = head
        while curr:
            new_node = Node(curr.val)
            old_to_new[curr] = new_node
            curr = curr.next

        curr = head
        while curr:
            node_new = old_to_new[curr]
            if curr.next: 
                node_new.next = old_to_new[curr.next]
            else:
                node_new.next = None

            if curr.random:
                node_new.random = old_to_new[curr.random]
            else:
                node_new.random = None
            curr = curr.next
        
        if head:
            return old_to_new[head]
        return None



        