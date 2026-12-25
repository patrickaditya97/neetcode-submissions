# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        carry = 0
        result = ListNode(-1)
        dummy = result
        while l1 or l2:
            l1_val = l1.val if l1 else 0
            l2_val = l2.val if l2 else 0

            sum_list = l1_val + l2_val + carry

            if sum_list > 9:
                carry = 1
            else:
                carry = 0
            
            dummy.next = ListNode(sum_list % 10)
            dummy = dummy.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        if carry != 0:
            dummy.next = ListNode(1)
            dummy = dummy.next
            
        return result.next

        
