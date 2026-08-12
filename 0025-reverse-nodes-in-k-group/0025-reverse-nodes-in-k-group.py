# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseKGroup(self, head, k):
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        count=0
        temp=head
        while temp and count<k:
            temp=temp.next
            count+=1

        if count<k:
            return head
        
        prev_node=None
        temp=head
        next_node=None

        for i in range(k):
            next_node=temp.next
            temp.next=prev_node
            prev_node=temp
            temp=next_node

        head.next=self.reverseKGroup(temp,k)
        return prev_node