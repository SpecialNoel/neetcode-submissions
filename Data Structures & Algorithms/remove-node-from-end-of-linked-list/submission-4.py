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
        
        # Calculate the position of the to-be-removed node from the beginning
        nFromBeginning = count - n

        # Remove the first node
        if nFromBeginning == 0: return head.next

        # Iterate until meet the to-be-removed node
        tmp = head
        for _ in range(1, nFromBeginning):
            tmp = tmp.next

        # Remove the node by skipping it
        tmp.next = tmp.next.next
        return head