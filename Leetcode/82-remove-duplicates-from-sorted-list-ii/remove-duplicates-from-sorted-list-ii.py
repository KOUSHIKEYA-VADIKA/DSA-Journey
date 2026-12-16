# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        dummy=ListNode(0)
        dummy.next=head
        temp=head
        prev=dummy

        while temp:
            if temp.next and temp.val==temp.next.val:
                while temp.next and temp.val==temp.next.val:
                    temp=temp.next
                prev.next=temp.next
            else:
                prev=temp
            temp=temp.next
        return dummy.next



