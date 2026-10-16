# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def buildTree(self, preorder, inorder):
        """
        :type preorder: List[int]
        :type inorder: List[int]
        :rtype: Optional[TreeNode]
        """
        
        pre_idx=[0]
        def BuildTree(left,right):

            if left>right:
                return None
            root_val=preorder[pre_idx[0]]
            pre_idx[0]+=1
            root=TreeNode(root_val)

            in_idx=inorder.index(root_val,left,right+1)

            root.left=BuildTree(left,in_idx-1)
            root.right=BuildTree(in_idx+1,right)
            return root
        return BuildTree(0,len(inorder)-1)
        


        