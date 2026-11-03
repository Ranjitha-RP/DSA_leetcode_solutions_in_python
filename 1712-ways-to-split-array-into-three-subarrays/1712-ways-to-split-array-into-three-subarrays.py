class Solution(object):
    def waysToSplit(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        MOD = 10**9 + 7
        n = len(nums)
        
        # Modify nums in-place to become the prefix sum array to save space
        for i in xrange(1, n):
            nums[i] += nums[i - 1]
            
        ans = 0
        
        # mid_min tracks the earliest valid index for the second cut
        # mid_max tracks the latest valid index for the second cut
        mid_min = 1
        mid_max = 1
        
        for left in xrange(n - 2):
            left_sum = nums[left]
            
            # 1. Advance mid_min until: nums[mid_min] >= 2 * left_sum
            if mid_min < left + 1:
                mid_min = left + 1
            while mid_min < n - 1 and nums[mid_min] < 2 * left_sum:
                mid_min += 1
                
            # 2. Advance mid_max until the right subarray condition breaks
            # i.e., nums[mid_max] <= (total_sum + left_sum) // 2
            if mid_max < left + 1:
                mid_max = left + 1
            while mid_max < n - 1 and nums[mid_max] <= (nums[-1] + left_sum) // 2:
                mid_max += 1
            
            # Accumulate the count of valid second cuts
            if mid_max > mid_min:
                ans = (ans + (mid_max - mid_min)) % MOD
                
        return ans


