class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        num_set = set(nums)
        n = len(nums)
        
        # Check every number that should be in the range [0, n]
        for i in range(n + 1):
            if i not in num_set:
                return i