class Solution(object):
    def minimumAbsDifference(self, arr):
        """
        :type arr: List[int]
        :rtype: List[List[int]]
        """
        # Sort the array in-place to minimize space complexity
        arr.sort()
        
        min_diff = float('inf')
        result = []
        
        # Single-pass scan to find minimum difference and collect pairs
        for i in range(len(arr) - 1):
            diff = arr[i + 1] - arr[i]
            
            # Case 1: Found a strictly smaller difference
            if diff < min_diff:
                min_diff = diff
                result = [[arr[i], arr[i + 1]]]  # Clear old pairs, start fresh
                
            # Case 2: Found another pair matching the current minimum difference
            elif diff == min_diff:
                result.append([arr[i], arr[i + 1]])
                
        return result
