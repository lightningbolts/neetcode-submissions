# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if head == None or head.next == None:
            return None
        
        left = head
        right = head
        i = 0

        while right != None and i < n:
            right = right.next
            i += 1
        
        # print(left.val, right.val)

        if i < n - 1:
            return head

        if right == None:
            left = left.next
            return left
        
        while right.next != None:
            left = left.next
            right = right.next
        
        # remove left.next node
        
        left.next = left.next.next
        
        return head