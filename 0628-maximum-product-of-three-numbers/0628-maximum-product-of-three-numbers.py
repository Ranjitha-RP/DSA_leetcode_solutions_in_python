class Solution(object):
    def maximumProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # Initialize the three largest numbers
        max1 = max2 = max3 = float('-inf')
        
        # Initialize the two smallest numbers (most negative)
        min1 = min2 = float('inf')
        
        # Find the 5 critical numbers in a single pass
        for num in nums:
            # Update the three largest values
            if num > max1:
                max3 = max2
                max2 = max1
                max1 = num
            elif num > max2:
                max3 = max2
                max2 = num
            elif num > max3:
                max3 = num
                
            # Update the two smallest values
            if num < min1:
                min2 = min1
                min1 = num
            elif num < min2:
                min2 = num
                
        # The maximum product is the larger of the two possible scenarios
        return max(max1 * max2 * max3, min1 * min2 * max1)

