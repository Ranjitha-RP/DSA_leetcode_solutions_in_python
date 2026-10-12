class Solution(object):
    def findErrorNums(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        expected_sum = n * (n + 1) // 2
        expected_sum_sq = n * (n + 1) * (2 * n + 1) // 6
        actual_sum = sum(nums)
        actual_sum_sq = sum(x * x for x in nums)
        diff1 = actual_sum - expected_sum
        diff2 = actual_sum_sq - expected_sum_sq
        sum_dm = diff2 // diff1
        duplicate = (sum_dm + diff1) // 2
        missing = sum_dm - duplicate
        
        return [duplicate, missing]

        