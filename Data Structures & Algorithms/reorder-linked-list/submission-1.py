# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        #reverse list from middle to end
        #merge the start with the middle

        start = slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        curr = slow.next
        slow.next = prev = None

        #reversed
        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next

        #curr ends none, prev is the last node (pointing back this time)
        while prev:
            next, nextTwo = start.next, prev.next
            start.next, prev.next = prev, next
            start, prev = next, nextTwo

