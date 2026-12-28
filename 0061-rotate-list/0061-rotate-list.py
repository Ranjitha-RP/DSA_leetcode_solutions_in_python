# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def rotateRight(self, head, k):
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        # Edge cases: empty list, single node, or no rotation needed
        if not head or not head.next or k == 0:
            return head
        
        # 1. Find the length of the list and locate the current tail
        length = 1
        tail = head
        while tail.next:
            tail = tail.next
            length += 1
        
        # 2. Reduce k using modulo (rotating by 'length' gives the same list)
        k = k % length
        if k == 0:
            return head
        
        # 3. Connect the tail to the head to form a circular linked list
        tail.next = head
        
        # 4. Find the new tail: it is (length - k - 1) steps from the head
        steps_to_new_tail = length - k - 1
        new_tail = head
        for _ in range(steps_to_new_tail):
            new_tail = new_tail.next
        
        # 5. The node right after new_tail is our new head; break the circle
        new_head = new_tail.next
        new_tail.next = None
        
        return new_head
