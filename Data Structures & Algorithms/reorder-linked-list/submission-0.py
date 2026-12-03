# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        # FIND MIDDLE 

        slow = head
        fast = head

        while fast and fast.next:

            slow = slow.next
            fast = fast.next.next

        backHalf = slow.next
        slow.next = None

        #REVERSE BACK HALF
        prev = None

        while backHalf:
            nxt = backHalf.next
            backHalf.next = prev # reverse direction
            prev = backHalf
            backHalf = nxt

        #MERGE the two

        frontHalf = head
        backHalf = prev
        dummy = ListNode()
        tail = dummy

        while backHalf:
            tail.next = frontHalf
            tail = tail.next
            frontHalf = frontHalf.next
            tail.next = backHalf
            tail = tail.next
            backHalf = backHalf.next

        tail.next = frontHalf
                
        