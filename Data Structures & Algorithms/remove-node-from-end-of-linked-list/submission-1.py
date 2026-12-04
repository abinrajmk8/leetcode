# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        l = 1
        p = head


        while p.next:
            p = p.next
            l += 1
        p = head
        
        if l ==n:
            return head.next
        for i in range(l-n-1):
            p = p.next
        
        p.next = p.next.next
        return head
        


            




