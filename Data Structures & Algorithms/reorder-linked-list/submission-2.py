# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        slow2 = slow.next
        slow.next = None
        prev = None
        while slow2:
            tmp = slow2.next
            slow2.next = prev
            prev = slow2
            slow2 = tmp
        
        sec = prev
        fir = head
        while fir and sec:
            tmp = fir.next
            tmp2 = sec.next
            fir.next = sec
            sec.next = tmp
            fir = tmp
            sec = tmp2
        
        