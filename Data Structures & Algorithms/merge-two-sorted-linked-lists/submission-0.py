# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        dummy = ListNode()
        tail = dummy
        currOne = list1
        currTwo = list2

        while currOne and currTwo:

            if currOne.val < currTwo.val:
                tail.next = currOne
                tail = currOne
                currOne = currOne.next
            else:
                tail.next = currTwo
                tail = currTwo
                currTwo = currTwo.next

        if currOne is None:
            tail.next = currTwo
        elif currTwo is None:
            tail.next = currOne

        return dummy.next


            
        