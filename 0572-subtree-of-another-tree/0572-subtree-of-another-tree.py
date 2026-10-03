# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSubtree(self, root, subRoot):
        """
        :type root: Optional[TreeNode]
        :type subRoot: Optional[TreeNode]
        :rtype: bool
        """

        def isidentical(node1,node2):
            
            if node1==None or node2==None:
                return node1==node2
            is_same_left=isidentical(node1.left,node2.left)
            is_same_right=isidentical(node1.right,node2.right)
            return is_same_left and is_same_right and node1.val==node2.val
         
        def subtree(node1,node2):
            if node1 is None:
                return False
            if isidentical(node1,node2):
                return True
            return (subtree(node1.left,node2)or subtree(node1.right,node2))
        return subtree(root,subRoot)
        