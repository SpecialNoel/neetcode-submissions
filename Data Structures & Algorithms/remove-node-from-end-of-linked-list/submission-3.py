# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        tmp = head

        # Find length of the list
        count = 0
        while tmp:
            tmp = tmp.next
            count += 1
        
        nFromBeginning = count - n
        if nFromBeginning == 0: return head.next

        tmp = head
        for _ in range(1, nFromBeginning):
            tmp = tmp.next

        tmp.next = tmp.next.next
        return head