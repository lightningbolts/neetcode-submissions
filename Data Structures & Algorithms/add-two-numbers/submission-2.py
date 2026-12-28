# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        if l1 == None and l2 == None:
            return None
        
        if l1 == None:
            return l2
        
        if l2 == None:
            return l1
        
        t1 = l1
        t2 = l2
        carry = 0
        head = ListNode()
        temp = head

        while t1 != None or t2 != None:
            t1_val = 0
            t2_val = 0
            if t1 != None:
                t1_val = t1.val
                t1 = t1.next
            if t2 != None:
                t2_val = t2.val
                t2 = t2.next

            s = t1_val + t2_val + carry
            # print(t1_val, t2_val, carry, s)
            if s >= 10:
                carry = 1
            else:
                carry = 0
            # print(t1_val, t2_val, carry, s)

            temp.next = ListNode(s % 10)
            temp = temp.next
        
        if carry != 0:
            temp.next = ListNode(carry)

        return head.next