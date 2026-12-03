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

        #forward pass

        if not head:
            return None

        curr = head
        second_pass = head
        translate = {}
        translate[None]=None

        while curr:
            newNode = Node(curr.val)
            translate[curr] = newNode
            curr = curr.next

        new_head = translate[head]
        currSecond = new_head
        
        while currSecond:
            currSecond.next = translate[second_pass.next]
            currSecond.random = translate[second_pass.random]

            currSecond = currSecond.next
            second_pass = second_pass.next

        return new_head

        

        


        