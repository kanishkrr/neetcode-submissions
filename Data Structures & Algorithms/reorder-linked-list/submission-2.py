# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        start = slow = fast = head
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next

        curr = slow.next
        slow.next = prev = None

        while curr:
            next = curr.next
            curr.next = prev
            prev, curr = curr, next

        while prev:
            next, nextTwo = start.next, prev.next
            start.next, prev.next = prev, next
            start, prev = next, nextTwo

