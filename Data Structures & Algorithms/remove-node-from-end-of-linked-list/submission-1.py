# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        counter = 0
        curr = head
        while curr:
            curr = curr.next
            counter += 1
        target = counter-n-1

        dummy = ListNode()
        dummy.next=head

        prev, i = dummy, -1
        while i < target:
            prev=prev.next
            i+=1
        
        if prev.next:
            prev.next = prev.next.next
        else:
            prev.next = None

        return dummy.next
        