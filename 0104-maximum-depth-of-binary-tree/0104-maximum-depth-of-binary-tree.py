# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def maxDepth(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        def max_depth(node):
            if node is None:
                return 0
            left_ht=max_depth(node.left)
            right_ht=max_depth(node.right)
            return max(left_ht,right_ht)+1
        return max_depth(root)
        

        