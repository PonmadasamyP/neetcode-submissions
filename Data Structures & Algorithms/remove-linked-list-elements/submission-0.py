# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        a=[]
        while head:
            a.append(head.val)
            head=head.next
        a=[i for i in a if i!=val]
        def f(a):
            if not a:
                return None
            s=ListNode(a[0])
            s.next=f(a[1:])
            return s
        return f(a)