# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 == None:
            return list2
        
        if list2 == None:
            return list1
        
        output = ListNode() # dummy
        
        temp1 = list1
        temp2 = list2
        cookie = output
        while temp1 != None and temp2 != None:
            # if temp1.val <= temp2.val:
            #     cookie.next = temp1
            #     temp1 = temp1.next
            # else:
            #     cookie.next = temp2
            #     temp2 = temp2.next
            if temp1.val <= temp2.val:
                cookie.next = ListNode(temp1.val)
                temp1 = temp1.next
            else:
                cookie.next = ListNode(temp2.val)
                temp2 = temp2.next
            cookie = cookie.next
        
        if temp1 == None:
            cookie.next = temp2
        
        if temp2 == None:
            cookie.next = temp1
        
        output = output.next
        return output

