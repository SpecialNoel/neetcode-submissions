# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # One pass (i.e. no separate iteration for counting list length)
        # Have two pointers, and keep their distance exactly n units
        # Once the right pointer reaches the end, the left pointer will be
        # the node just before the to-be-removed node

        dummy = ListNode(0, head) # handle the deletion of the first node
        left = dummy
        right = head

        # Move right pointer n units a from left pointer
        while n > 0:
            right = right.next
            n -= 1
        
        # Move both pointers together until right reaches the end
        while right:
            left = left.next
            right = right.next
        
        # Skip the node after the left pointer
        left.next = left.next.next
        return dummy.next
