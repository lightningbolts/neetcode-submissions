# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head == None:
            return None
        
        # traverse
        fast = head
        slow = head
        while fast != None:
            fast = fast.next

            if fast != None:
                fast = fast.next
                slow = slow.next

        # fast points to last
        # slow points to half

        # create two lists
        second = slow.next
        slow.next = None

        # reverse second list
        if second == None:
            return

        t0 = None
        t1 = second
        t2 = second.next

        while t2 != None:
            temp = t2.next
            t2.next = t1
            t1.next = t0
            t0 = t1
            t1 = t2
            t2 = temp

        # t1 is our head to second list

        # merge two lists
        dummy = ListNode()
        dummy_temp = dummy
        temp1 = head
        temp2 = t1

        while temp1 != None and temp2 != None:
            dummy_temp.next = temp1
            temp = temp1.next
            temp1 = temp2
            temp2 = temp
            dummy_temp = dummy_temp.next
        
        if temp1 == None and temp2 == None:
            return
        elif temp1 == None:
            dummy_temp.next = temp2
        elif temp2 == None:
            dummy_temp.next = temp1
        
        head = dummy.next