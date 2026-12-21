# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, a1: Optional[ListNode], a2: Optional[ListNode]) -> Optional[ListNode]:
        d=ListNode(0)
        t=d
        while a1 and a2:
            if a1.val<=a2.val:
                t.next=a1
                a1=a1.next
            else:
                t.next=a2
                a2=a2.next
            t=t.next
        if a1:
            t.next=a1
        else:
            t.next=a2
        return d.next