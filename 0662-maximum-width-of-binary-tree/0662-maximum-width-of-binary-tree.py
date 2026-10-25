# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def widthOfBinaryTree(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        if not root:
            return 0
        max_width=0
        queue=deque([(root,0)])
        while queue:
            level_length=len(queue)
            _,level_st_idx=queue[0]
            first_idx=0
            last_idx=0
            for i in range(level_length):
                node,idx=queue.popleft()
                normalized_idx=idx-level_st_idx
                if i == 0:
                    first_idx = normalized_idx
                if i == level_length - 1:
                    last_idx = normalized_idx
                
                if node.left:
                    queue.append((node.left, 2 * normalized_idx))
                if node.right:
                    queue.append((node.right, 2 * normalized_idx + 1))
            
            # Calculate width of the current level
            current_width = last_idx - first_idx + 1
            max_width = max(max_width, current_width)
            
        return max_width   

        