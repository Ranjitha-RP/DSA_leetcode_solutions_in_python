# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSameTree(self, p, q):
        """
        :type p: Optional[TreeNode]
        :type q: Optional[TreeNode]
        :rtype: bool
        """
        def same(node1,node2):
            if node1==None or node2==None :
                return node1==node2
            is_left_subtree_same=same(node1.left,node2.left)
            is_right_subtree_same=same(node1.right,node2.right)
            return is_left_subtree_same and is_right_subtree_same and node1.val ==node2.val
        return same(p,q)
