# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def diameterOfBinaryTree(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        ans=[0]
        def height(node1):
            
            if node1==None:
                return 0
            left_ht=height(node1.left)
            right_ht=height(node1.right)
            ans[0]=max(left_ht+right_ht,ans[0])
            return max(left_ht ,right_ht)+1
        height(root)
        return ans[0]

        