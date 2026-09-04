class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        i=len(nums)-1
        j=len(nums)-2
        num1=nums[i]
        num2=nums[j]
        val1=num1-1
        val2=num2-1
        max_product=val1*val2
        return max_product
        