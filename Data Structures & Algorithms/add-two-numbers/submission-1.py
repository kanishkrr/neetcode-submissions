# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        tail = ListNode()
        dummy = tail
        while l1 or l2 or carry>0:
            digitOne = l1.val if l1 else 0
            digitTwo = l2.val if l2 else 0

            calculation = digitOne + digitTwo + carry
            carry = 0
            if calculation>9:
                carry = calculation // 10
                calculation = calculation % 10

            node = ListNode(calculation)
            dummy.next = node
            dummy = dummy.next
            
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        
        if carry > 0:
            node = ListNode(carry)
            dummy.next = node
        
        return tail.next



