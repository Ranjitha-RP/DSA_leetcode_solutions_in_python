# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        """
        :type root: TreeNode
        :type p: TreeNode
        :type q: TreeNode
        :rtype: TreeNode
        """
        def lca(node,l,r):
            if node==None:
                return None
            if node ==l or node==r:
                return node
            left_lca=lca(node.left,l,r)
            right_lca=lca(node.right,l,r)
            if left_lca and right_lca:
                return node
            elif left_lca != None:
                return left_lca
            else:
                return right_lca
        return lca(root,p,q)

