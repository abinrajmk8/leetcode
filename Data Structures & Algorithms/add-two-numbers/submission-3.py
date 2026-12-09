# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        p, q = l1, l2
        dummy = ListNode()
        curr = dummy
        carry = 0

        while p or q or carry:
            v1 = p.val if p else 0
            v2 = q.val if q else 0

            total = v1 + v2 + carry
            carry = total // 10

            curr.next = ListNode(total % 10)
            curr = curr.next

            if p:
                p = p.next
        
            if q:
                q = q.next
        return dummy.next

            
            
