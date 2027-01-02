# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        dummy = ListNode()
        tail = dummy

        currOne, currTwo = list1, list2
        while currOne and currTwo:
            if currOne.val < currTwo.val:
                tail.next = currOne
                currOne = currOne.next
            else:
                tail.next = currTwo
                currTwo = currTwo.next
            tail = tail.next

        if currOne or currTwo:
            tail.next = currOne or currTwo
        
        return dummy.next