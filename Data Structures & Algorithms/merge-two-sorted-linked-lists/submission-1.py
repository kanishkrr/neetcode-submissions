# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        tail=ListNode()
        dummy = tail
        currOne = list1
        currTwo = list2

        while currOne or currTwo:
            if currOne and currTwo:
                if currOne.val < currTwo.val:
                    dummy.next = currOne
                    currOne = currOne.next
                else:
                    dummy.next = currTwo
                    currTwo = currTwo.next
            elif currOne:
                dummy.next = currOne
                currOne = currOne.next
            else:
                dummy.next = currTwo
                currTwo = currTwo.next
            dummy=dummy.next

        return tail.next