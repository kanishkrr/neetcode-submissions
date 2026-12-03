# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        # go through the lists 
        
        dummy = ListNode()
        tail = dummy
        first = l1
        second = l2
        carry = 0

        while first or second or carry > 0:

            newNode = ListNode()

            value = 0

            if first: value += first.val
            if second: value += second.val

            if first: first = first.next
            if second: second = second.next

            value += carry

            carry = value // 10
            value = value % 10

            newNode.val = value

            tail.next = newNode
            tail = newNode

        return dummy.next


        